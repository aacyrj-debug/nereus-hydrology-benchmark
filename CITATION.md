# Citation and attribution

## Australian source data

Fowler, Keirnan; Acharya, Suwash Chandra; Addor, Nans; Chou, Chihchung; Peel, Murray (2020): CAMELS-AUS v1: Hydrometeorological time series and landscape attributes for 222 catchments in Australia [dataset]. PANGAEA. https://doi.org/10.1594/PANGAEA.921850

Dataset license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). License and attribution checked against the provider landing page on 30 December 2026: https://doi.pangaea.de/10.1594/PANGAEA.921850

`previsoes.csv.gz` and `resultados.csv` are **derived** results: weekly model probabilities/events and summary performance estimates. They are not the original timeseries. Filtering, feature engineering and probabilistic scoring were performed by the NEREUS analysis. The original NEREUS III documentation assigns derived calculations CC BY 4.0; these files retain that license.

## Model lineage: Brazilian source

Chagas, V. B. P., Chaffe, P. L. B., Addor, N., Fan, F. M., Fleischmann, A. S., Paiva, R. C. D., and Siqueira, V. A. (2020): CAMELS-BR: Hydrometeorological time series and landscape attributes for 897 catchments in Brazil. Earth System Science Data. https://doi.org/10.5194/essd-12-2075-2020 ; CAMELS-BR v1.1 archive https://doi.org/10.5281/zenodo.3964745 .

The earlier NEREUS II report identifies CC BY 4.0 for the source data and its own derived data/calculations. A subsequent license check on 30 December 2026 confirmed that the official indexed [exact Zenodo record 3964745](https://zenodo.org/records/3964745) lists CC BY 4.0; the direct page could not be opened in that check. No Brazilian data files were copied; `pesos.csv` contains only the 22 archived coefficients and normalization terms from the local model fits, matched exactly to NEREUS II's coefficient table.

The unsuccessful attempt to obtain newer Brazilian data is documented in the original reports. No Brazilian v1.2 data entered NEREUS III.

## NEREUS code and release

The NEREUS project is independent exploratory work developed with AI-assisted computational tooling. The project owner authorizes MIT for project-owned code; named external contributors and publication identifiers are not claimed. The archive is not a paper or a published research article.
