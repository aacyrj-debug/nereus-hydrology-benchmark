# NEREUS III | Validação externa congelada
Abra NEREUS-III.html offline. O protocolo, pesos e script de previsão preservam os hashes calculados antes de medir os resultados. Registro local sem autoridade de tempo externa. Não se treina nenhum modelo.
## Verificar
Em diretório próprio, Linux x86-64, Python 3.12, sha256sum e curl. Em ambiente virtual:
```
sha256sum -c MANIFESTO
python -m pip install -r requirements.txt
python conferir.py
```
O último comando confere as métricas usando apenas as previsões empacotadas. Para réplica integral com rede e espaço para ~915 MiB de originais:
```
sh baixar.sh
sha256sum -c TRAVA
sha256sum -c MODELO
python validar.py
sha256sum -c RESULTADOS
python conferir.py --diario
```
Se o espelho oficial mudar, o script para na verificação. SHA256 lista hashes locais dos arquivos baixados diretamente da fonte, não assinaturas do editor. Pequenas diferenças de ponto flutuante ou compressão podem mudar hashes em outras plataformas. A réplica integral foi feita no mesmo ambiente. No primeiro teste do verificador independente as datas tiveram origens diferentes nos arquivos brutos. Corrigimos apenas o alinhamento por data no verificador. O programa principal já verificava o calendário completo de ambas as séries de 1990 a 2014 e permaneceu congelado.
## Origem
Fowler, Keirnan; Acharya, Suwash Chandra; Addor, Nans; Chou, Chihchung; Peel, Murray (2020): CAMELS-AUS v1: Hydrometeorological time series and landscape attributes for 222 catchments in Australia [dataset]. PANGAEA, https://doi.org/10.1594/PANGAEA.921850 . CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ . Seleção, previsões e cálculos derivados sob a mesma licença. Arquivos individuais oficiais em https://doi.pangaea.de/10.1594/PANGAEA.921850?format=html . 02 contém localização, horários, área e aninhamento. 03 streamflow_mmd.csv é vazão observada sem preenchimento em mm/dia. 05 precipitation_AWAP.csv é precipitação em mm/dia. Units_01_TimeseriesData.pdf documenta unidades e produtos.
NEREUS II (SHA256 do ZIP 5e62ec264aa44f028b68afc831b5b4fdb00258ed8165fab5fdcd95a50634b157) fornece as linhas baixa,local dos modelos base e novo. pesos.csv mantém os algarismos publicados. A referência é a regressão local do II, não o modelo central sem limiar. O modelo ampliado tem seu próprio vetor ajustado no II, inclusive para as variáveis comuns. A diferença não é um efeito causal da recessão. Fonte original brasileira https://doi.org/10.5281/zenodo.3964745 . Nova tentativa de acesso ao registro 15025488 do Zenodo devolveu HTTP 403. Nenhum dado brasileiro novo entrou na avaliação.
## Arquivos
selecao.csv registra critérios da amostra. semanas=0 para excluídos sem avaliação. previsoes.csv.gz contém data de emissão, posto, y (ocorrência), estado (persistência), sazonal (frequência mensal), base e novo (probabilidades). postos.csv contém erros médios, contagens e diferenças por posto em cada teste. resultados.csv agrega dando peso igual a cada posto. inf/sup vêm do bootstrap por posto, ano_inf/ano_sup do bootstrap sincronizado por ano. Os percentuais dividem a diferença entre médias pelo erro médio da base. Os dois períodos e a seleção com ≥90% são subconjuntos da análise global. Não somar essas contagens. conferir.py reconstrói todas as métricas médias de Brier e, com --diario, recalcula por outra implementação a primeira, central e última emissão de cada posto. Não há substituição de dados ausentes. Não usar para alertas.
