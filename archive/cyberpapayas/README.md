# MVP 0 · CyberPapayas source snapshot

This is a historical backup of the seven files in
[the original `src/data` tree](https://github.com/CyberPapayas/cyberpapayas.github.io/tree/53685a061e334b4660f745d1e11b1984ca36a20d/src/data).
It preserves exact bytes and relative paths, not a runnable copy of the site.
The TypeScript files are archived source, not CDDC tooling.

**Rights:** the [source README](https://github.com/CyberPapayas/cyberpapayas.github.io/blob/53685a061e334b4660f745d1e11b1984ca36a20d/README.md#L124)
states that no license was added. The CDDC dedication does not relicense
these files. Confirm redistribution rights before publishing or importing
material into the catalogs.

Treat `src/data/` and [manifest.json](manifest.json) as immutable. Exclude
them from formatting, translation, and catalog generation. Record any future
snapshot separately.

## Verify and restore

From this directory in PowerShell, restore to a new temporary directory:

```powershell
$manifest = Get-Content -Raw -Encoding UTF8 manifest.json | ConvertFrom-Json
$dest = Join-Path $env:TEMP "cyberpapayas-$([guid]::NewGuid())"
New-Item -Type Directory -Path "$dest/src" -ErrorAction Stop | Out-Null
Copy-Item src/data "$dest/src/data" -Recurse -ErrorAction Stop
foreach ($file in $manifest.files) {
    $copy = Get-Item (Join-Path $dest $file.path) -ErrorAction Stop
    $hash = (Get-FileHash $copy.FullName -Algorithm SHA256).Hash
    if ($hash -ne $file.sha256 -or $copy.Length -ne $file.bytes) {
        throw "Mismatch: $($file.path)"
    }
}
Write-Output "Verified restore: $dest"
```

Before retiring the source files, repeat this check from a fresh clone of
the published backup and verify the site can build without the originals.
