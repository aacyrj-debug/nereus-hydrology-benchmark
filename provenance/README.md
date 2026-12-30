# Archive lineage

Original NEREUS III archive checksum (SHA-256):
`cff7ad291e557017ffbacb4472a391b38124cafd2b3bbacb5a8c542e7d824fd2`.
Its ZIP CRC passed and all 16 out of 16 members listed by its original manifest matched their SHA-256 digests. The list is retained in `original-iii-manifest.sha256` and is not the candidate manifest.

Original NEREUS II archive checksum (SHA-256):
`5e62ec264aa44f028b68afc831b5b4fdb00258ed8165fab5fdcd95a50634b157`.
Its CRC passed and all 21 out of 21 original listed member hashes matched. The coefficient table `coeficientes.csv` checksum is `f18faa6c662208e361de3cc5b8b405723b7549a9ecd1437947d9e95dccd52fad`. The 22 rows filtered by `alvo=baixa, teste=local` are identical as records, in the same order, to the 22 rows of NEREUS III `pesos.csv`. This independently checks the model-input handoff, without rerunning the training.

See `source-map.tsv` for exact source mapping and exclusions. The candidate copies 14 allowlisted III members byte-for-byte. Three old output members were omitted:
- `selecao.csv`: full catchment location and selection table, not required by offline regression.
- `postos.csv`: derived per-site summary reproducible from archive predictions, not required in the offline check.
- `NEREUS-III.html`: historical duplicate visual report; its findings are summarized in the new README.

The original `RESULTADOS` file still references the two omitted result tables; this is intentional because the complete data reproduction generates them. The original models, protocol and weights are unchanged, including their locks. The original README is retained as historical documentation. No raw source dataset ZIPs are included in the candidate.

The new README, license/provenance notes, tests and candidate manifest are publication preparation additions, not historical output. Distinguish all future runs from the original December 26 analysis.
