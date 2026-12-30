# NEREUS III — External hydrological benchmark

**Independent exploratory study.** No clinical use, forecast service or claim of a new discovery.

A frozen transfer experiment: does adding a low-flow recession feature to a local probabilistic reference model improve seven-day low-flow prediction in geographically independent Australian catchments? It did **not** confirm the proposed benefit.

## Main historical result — 26 December 2026

| Model | Mean Brier score (lower is better) |
| --- | ---: |
| Monthly historical frequency | 0.146416 |
| Persistence | 0.046853 |
| Local reference | 0.035507 |
| Reference + recession | 0.035851 |

- 76 catchments; 57,716 weekly observations; 10,437 event-weeks.
- Only 20 of 76 sites improved. The relative score change, expressed as improvement, was **−0.969%** (an increase in error).
- Absolute gain was −0.000344; paired catchment-bootstrap 95% interval [−0.001043, +0.000409], crossing zero.
- The pre-specified criterion required at least 1% improvement, a positive interval, and gain in both time blocks. None was met.
- Model coefficients, transformations and protocol were retained from the earlier Brazilian experiment. The freeze was recorded locally; there was no independent public timestamp, pre-registration or peer review.

**Interpretation:** the simpler reference remains preferable in this benchmark. This is a retrospective evaluation of probabilistic accuracy; it does not estimate avoided damages or the effects of interventions, and it must not be used as an operational warning.

## Reproduce the offline checks

Python 3.12 with the versions in `requirements.txt` is the recorded environment. Create a virtual environment if needed. Installing dependencies may use the network; no new dependency downloads are required when those versions are already installed.

```bash
python -m pip install -r requirements.txt
sha256sum -c MANIFEST.sha256
sha256sum -c TRAVA
sha256sum -c MODELO
python -B conferir.py
python -B -m unittest discover -s tests -v
```

`conferir.py` rechecks all Brier point estimates from the actual archived predictions. The new isolated regression tests also recompute these metrics independently with Python's standard library, check source locks, model-term integrity, input coverage, and malformed/duplicate row handling. They do **not** rerun feature extraction from source rainfall and flow data, rebuild the trained models or verify the bootstrap intervals independently. The original report records a separate 228-emission direct check; this package's offline checks do not repeat it.

## Full reproduction from the public source (optional)

Use a separate disposable copy of this candidate; the following workflow downloads roughly 915 MiB of source material and overwrites the generated result files in its working directory. Network and available disk space are required. The current publication-candidate audit did not download or execute this full workflow.

```bash
sh baixar.sh
sha256sum -c SHA256
sha256sum -c TRAVA
sha256sum -c MODELO
python -B validar.py
sha256sum -c RESULTADOS
python -B conferir.py --diario
```

The source file hashes are historical locally recorded downloads, not signed checksums from the publisher. If a source archive has changed, stop and investigate rather than replacing expected hashes. Different numerical libraries/platforms can change floating-point or gzip bytes.

## Data and attribution

Original Australian source: CAMELS-AUS v1, PANGAEA DOI [10.1594/PANGAEA.921850](https://doi.org/10.1594/PANGAEA.921850), CC BY 4.0. This release candidate includes the historical derived predictions and aggregate metrics solely as reproducibility fixtures; it does not include raw rainfall, flow archives, coordinate tables, or user information. See [CITATION.md](CITATION.md) and [LICENSES.md](LICENSES.md).

The original analysis code and locked model inputs are unchanged. This package was selected from verified archival members and supplemented with documentation and tests. The historical protocol is available in [protocolo.md](protocolo.md), with archive lineage in [provenance/README.md](provenance/README.md).

## Resumo em português

O teste externo transferiu, sem recalibrar, um modelo brasileiro de recessão e sua referência local para 76 bacias australianas. O erro de Brier médio aumentou aproximadamente 0,97%; os intervalos incluem zero e nenhum dos três critérios de desempenho foi atingido. Não houve confirmação de benefício geral. A validação externa geográfica não substitui nova validação temporal no Brasil.

O pacote preserva código e pesos congelados, previsões derivadas e métricas históricas, com testes de regressão offline. Não inclui dados brutos, credenciais, arquivos pessoais, histórico Git ou prontuários. A réplica completa precisa dos arquivos públicos da fonte, baixados separadamente. Trata-se de pesquisa exploratória computacional, não de um serviço de alerta.

## Release status

The project owner has authorized MIT for the project-owned code listed in LICENSE-SCOPE.md. Historical derived data remain CC BY 4.0 under their original terms. See LICENSES.md and CITATION.md. No peer review or external scientific confirmation is claimed.
