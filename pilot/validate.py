"""Run the offline contract checks against fictional fixtures."""
import sys
import unittest
from copy import deepcopy


def offline(event, args):
    if event in {"socket.connect", "socket.getaddrinfo", "socket.sendto"}:
        raise RuntimeError(f"Network access forbidden during validation: {event}")


sys.addaudithook(offline)

from jsonschema import ValidationError
from rdflib import Graph, Literal, Namespace, RDF, RDFS

from contract import ROOT, check_graph, compact, expand, read_json

V = Namespace("https://example.invalid/mvp1/terms/")
ID = Namespace("https://example.invalid/mvp1/id/")
TYPES = ("CDP", "CDAC", "CDA", "CDAV")
LINKS = ("associatedWithActivity", "involvesAsset", "potentiallyExposedThrough")


class MigrationTests(unittest.TestCase):
    def test_archived_catalogs(self):
        source = ROOT.parent / "archive/cyberpapayas/src/data"
        diagnostic = read_json(source / "diagnostico.json")
        assets = read_json(source / "cda.json")["assets"]
        documents = []
        for kind in TYPES:
            path = ROOT / "catalogs" / f"{kind}.jsonld"
            doc = read_json(path)
            self.assertTrue(all(n["@type"] == kind for n in doc["@graph"]))
            documents.append((path, doc))
        graph = expand(documents)
        check_graph(graph)
        vectors = set(graph.subjects(RDF.type, V.CDAV))
        self.assertEqual(len(vectors), 6)
        for lang in ("es", "en"):
            labels = {str(label) for vector in vectors
                      for label in graph.objects(vector, RDFS.label)
                      if label.language == lang}
            self.assertEqual(len(labels), len(vectors))

        def expected(kind, labels):
            # Initial provisional IDs follow the immutable snapshot's order.
            return {label: ID[f"{kind}-{i:03}"] for i, label in enumerate(labels, 1)}

        profiles = expected("CDP", diagnostic["perfiles"])
        activities = expected("CDAC", diagnostic["actividades"])
        by_key = {a["key"]: ID[a["id"]] for a in assets}
        for kind, labels in (("CDP", profiles), ("CDAC", activities),
                             ("CDA", {a["title"]: by_key[a["key"]] for a in assets})):
            self.assertEqual(set(graph.subjects(RDF.type, V[kind])), set(labels.values()))
            for text, iri in labels.items():
                self.assertIn((iri, RDFS.label, Literal(text, lang="es")), graph)
        for asset in assets:
            self.assertIn((by_key[asset["key"]], RDFS.comment,
                           Literal(asset["description"], lang="es")), graph)
        self.assertEqual(set(graph.subject_objects(V.associatedWithActivity)), {
            (profiles[name], activities[activity])
            for name, profile in diagnostic["perfiles"].items()
            for activity in profile["actividades"]
        })
        self.assertEqual(set(graph.subject_objects(V.involvesAsset)), {
            (activities[name], by_key[key])
            for name, keys in diagnostic["actividades"].items() for key in keys
        })


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.documents = []
        for kind in TYPES:
            path = ROOT / "fixtures" / f"{kind}.jsonld"
            self.documents.append((path, read_json(path)))

    def test_expanded_links_and_shared_targets(self):
        graph = expand(self.documents)
        check_graph(graph)
        for source, link, target in zip(TYPES, LINKS, TYPES[1:]):
            expected = {(ID[f"{source}-{a}"], ID[f"{target}-{b}"])
                        for a in ("001", "1000") for b in ("001", "1000")}
            self.assertEqual(set(graph.subject_objects(V[link])), expected)

    def test_vocabulary(self):
        graph = Graph().parse(ROOT / "vocabulary/mvp1.jsonld", format="json-ld")
        self.assertEqual(set(graph.subjects(RDF.type, RDFS.Class)), {V[t] for t in TYPES})
        self.assertEqual(set(graph.subjects(RDF.type, RDF.Property)), {V[r] for r in LINKS})
        for source, link, target in zip(TYPES, LINKS, TYPES[1:]):
            self.assertEqual(set(graph.objects(V[link], RDFS.domain)), {V[source]})
            self.assertEqual(set(graph.objects(V[link], RDFS.range)), {V[target]})

    def test_invalid_record_identifiers(self):
        for _, doc in self.documents:
            for suffix in ("01", "a01", "001\n"):
                bad = deepcopy(doc)
                node = bad["@graph"][0]
                node["@id"] = f"id:{node['@type']}-{suffix}"
                with self.subTest(identifier=node["@id"]), self.assertRaises(ValidationError):
                    compact.validate(bad)

    def test_required_languages_and_values(self):
        for field in ("label", "description"):
            for lang in ("en", "es"):
                for empty in (True, False):
                    doc = deepcopy(self.documents[0][1])
                    values = doc["@graph"][0][field]
                    if empty:
                        values[lang] = ""
                    else:
                        del values[lang]
                    with self.subTest(field=field, lang=lang, empty=empty):
                        with self.assertRaises(ValidationError):
                            compact.validate(doc)

    def test_extra_language_literals(self):
        node = self.documents[0][1]["@graph"][0]
        for field, predicate in (("label", RDFS.label), ("description", RDFS.comment)):
            for tag in ("fr-CA", "es-419", "zh-Hant", "i-klingon", "x-pilot"):
                node[field][tag] = "Test"
                graph = expand(self.documents)
                self.assertIn((ID["CDP-001"], predicate, Literal("Test", lang=tag)), graph)

    def test_invalid_language_tags(self):
        for field in ("label", "description"):
            for tag in ("fr_CA", "unknown", "en-XX-invalid9", "en-u", "de-1901-1901"):
                doc = deepcopy(self.documents[0][1])
                doc["@graph"][0][field][tag] = "Test"
                with self.subTest(field=field, tag=tag), self.assertRaises(ValidationError):
                    compact.validate(doc)

    def test_remote_and_displaced_contexts(self):
        path, doc = self.documents[0]
        with self.assertRaisesRegex(ValueError, "context location"):
            expand([(path.parent.parent / path.name, doc)])
        doc["@context"] = "https://example.invalid/context"
        with self.assertRaises(ValidationError):
            expand(self.documents)

    def test_duplicate_ids(self):
        path, doc = self.documents[0]
        with self.assertRaisesRegex(ValueError, "duplicate identifier"):
            expand(self.documents + [(path.with_name("another.jsonld"), doc)])
        doc["@graph"].append(deepcopy(doc["@graph"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate identifier"):
            expand(self.documents)

    def test_wrong_source_type(self):
        for i, link in enumerate(LINKS):
            graph = expand(self.documents)
            graph.add((ID["CDAV-001"], V[link], ID[f"{TYPES[i+1]}-001"]))
            with self.subTest(link=link), self.assertRaisesRegex(ValueError, "ClassConstraintComponent"):
                check_graph(graph)

    def test_one_asset_and_unknown_pair(self):
        self.documents[1][1]["@graph"][0]["involvesAsset"].pop()
        del self.documents[2][1]["@graph"][0]["potentiallyExposedThrough"]
        graph = expand(self.documents)
        check_graph(graph)
        self.assertFalse(list(graph.objects(ID["CDA-001"], V.potentiallyExposedThrough)))

    def test_schema_requires_activity_assets(self):
        for absent in (True, False):
            doc = deepcopy(self.documents[1][1])
            activity = doc["@graph"][0]
            if absent:
                del activity["involvesAsset"]
            else:
                activity["involvesAsset"] = []
            with self.subTest(absent=absent), self.assertRaises(ValidationError):
                compact.validate(doc)

    def test_shacl_requires_activity_assets(self):
        graph = expand(self.documents)
        graph.remove((ID["CDAC-001"], V.involvesAsset, None))
        with self.assertRaisesRegex(ValueError, "MinCountConstraintComponent"):
            check_graph(graph)

    def test_unresolved_references(self):
        for i, link in enumerate(LINKS):
            docs = deepcopy(self.documents)
            docs[i][1]["@graph"][0][link][0]["@id"] = f"id:{TYPES[i+1]}-999"
            with self.subTest(link=link), self.assertRaisesRegex(ValueError, "ClassConstraintComponent"):
                check_graph(expand(docs))

    def test_wrong_target_types_without_inference(self):
        for i, link in enumerate(LINKS):
            graph = expand(self.documents)
            target = ID[f"{TYPES[i+1]}-001"]
            graph.set((target, RDF.type, V.CDP))
            with self.subTest(link=link), self.assertRaisesRegex(ValueError, "ClassConstraintComponent"):
                check_graph(graph)

    def test_schema_rejects_wrong_or_repeated_targets(self):
        for i, link in enumerate(LINKS):
            for target in ("id:CDP-001", f"id:{TYPES[i+1]}-001"):
                doc = deepcopy(self.documents[i][1])
                doc["@graph"][0][link].append({"@id": target})
                with self.subTest(link=link, target=target), self.assertRaises(ValidationError):
                    compact.validate(doc)

    def test_unknown_class_or_relationship(self):
        for field, value in (("@type", "CDT"), ("unknownLink", [])):
            doc = deepcopy(self.documents[0][1])
            doc["@graph"][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValidationError):
                compact.validate(doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
