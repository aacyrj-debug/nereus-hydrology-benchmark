#!/bin/sh
set -eu
for f in 02_location_boundary_area.zip 03_streamflow.zip 05_hydrometeorology.zip Units_01_TimeseriesData.pdf; do
 if [ ! -f "$f" ]; then curl -fsSL "https://download.pangaea.de/dataset/921850/files/$f" -o "$f" & fi
done
wait
sha256sum -c SHA256
