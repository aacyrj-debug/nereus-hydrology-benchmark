# Review record — 30 December 2026

Scope: offline publication preparation of the archived NEREUS III analysis. This review used Python 3.12.16, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0, matching the dependency versions recorded by the original package.

## Verified in this review

- Both original archive CRC checks passed; all 16 III and all 21 II manifest member digests matched. The selected 22 model weight records matched the exact corresponding NEREUS II records.
- All 14 allowlisted candidate files match the source members byte-for-byte; three original III outputs are deliberately omitted.
- Eight narrowly scoped privacy and secret patterns (standard keys/tokens, credential assignments, email, private local paths, private artifact links, formatted national IDs, and owner/workplace strings) were checked in text and decompressed prediction fixture content. No match was found. Review also inspected source mapping and the schema/domain of the 57,716 prediction records; only public hydrological station codes and dates, binary outcomes, persistence and probabilities occur. No prohibited archive or Git metadata was present. These checks are not a guarantee against all possible undiscovered sensitive information.
- The original `TRAVA` (2 files) and `MODELO` (1 file) hashes passed; the original offline verifier returned “Previsões e tabelas consistentes”.
- Six regression tests passed: input coverage, source locks, weights, malformed/duplicate controls, archived-result recomputation and the original verifier subprocess. The independent standard-library test recomputed all mean Brier point estimates, counts, gains and numbers of improved catchments for all four result groups within the stated tolerances. It checked the stored interval crossing zero; did not independently recompute bootstrap intervals.
- Primary-source licensing was confirmed for the actual CAMELS-AUS v1 dataset (PANGAEA, CC BY 4.0). Its raw archives were not copied or downloaded.

## Remaining limits before release

No full source-data download, recalculation of all model predictions from daily data, training rerun, peer review, Windows test or separate independent external scientific confirmation took place in this review. Historical metrics remain those of the archived study. The exact CAMELS-BR v1.1 license text was not independently accessible in this review; the original NEREUS II documentation explicitly identifies CC BY 4.0 for source and derived calculations. No raw Brazilian data are present.

The original code/documentation had no explicit code-license file. Confirm the rightsholder, contributor/AI-use attribution, and public code license before publishing. The CC BY 4.0 derived-data notices must remain separate. Do not represent this private candidate as a published paper, a clinical tool, a verified scientific discovery, or a guaranteed benefit/program application.

Subsequent release preparation (30 December 2026): project owner authorized MIT for listed project-owned software. Exact CAMELS-BR v1.1 Zenodo record 3964745 returned CC BY 4.0 in official indexed search; direct page access was unavailable. Existing derived data remain CC BY 4.0, and no raw Brazilian data are distributed. This update is separate from the earlier review.
