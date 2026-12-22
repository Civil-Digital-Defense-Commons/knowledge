"""Validate compact catalog documents before merging them into an RDF graph."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from pyshacl import validate
from rdflib import Graph

from language_tags import valid_tag

ROOT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


schema = read_json(ROOT / "schemas/catalog.schema.json")
Draft202012Validator.check_schema(schema)
formats = FormatChecker()
formats.checks("bcp47")(valid_tag)
compact = Draft202012Validator(schema, format_checker=formats)
shapes = Graph().parse(ROOT / "shapes/mvp1.jsonld", format="json-ld")


def expand(documents):
    seen = set()
    for path, document in documents:
        compact.validate(document)
        for record in document["@graph"]:
            identifier = record["@id"]
            if identifier in seen:
                raise ValueError(f"{path}: duplicate identifier {identifier}")
            seen.add(identifier)

    graph = Graph()
    for path, document in documents:
        context = (path.parent / document["@context"]).resolve()
        if context != ROOT / "contexts/mvp1-v0.1.jsonld":
            raise ValueError(f"{path}: unexpected context location")
        local = {**document, "@context": read_json(context)["@context"]}
        graph.parse(data=json.dumps(local), format="json-ld", publicID=path.as_uri())
    return graph


def check_graph(graph):
    conforms, _, report = validate(graph, shacl_graph=shapes, inference="none")
    if not conforms:
        raise ValueError(report)
