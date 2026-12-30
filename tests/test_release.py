"""Offline release regression checks; no network and no model refit."""
from __future__ import annotations

import csv
import gzip
import hashlib
import math
import re
import subprocess
import sys
import unittest
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["data", "posto", "y", "estado", "sazonal", "base", "novo"]
METRICS = {"estado": "persistencia", "sazonal": "sazonal",
           "base": "base", "novo": "novo"}


def validate_records(rows):
    seen = set()
    by_station = defaultdict(list)
    for row in rows:
        if list(row) != FIELDS or not re.fullmatch("[A-Z0-9]+", row["posto"]):
            raise ValueError("unexpected fixture schema")
        day = date.fromisoformat(row["data"])
        if not date(2000, 1, 1) <= day <= date(2014, 12, 31):
            raise ValueError("date outside historical evaluation")
        key = (row["posto"], day)
        if key in seen:
            raise ValueError("duplicate station/date")
        seen.add(key)
        numeric = {k: float(row[k]) for k in FIELDS[2:]}
        if any(not math.isfinite(x) or not 0 <= x <= 1
               for x in numeric.values()):
            raise ValueError("non-probability or non-binary observation")
        if numeric["y"] not in (0, 1) or numeric["estado"] not in (0, 1):
            raise ValueError("observation and persistence must be binary")
        by_station[row["posto"]].append((day, numeric))
    for records in by_station.values():
        days = sorted(day for day, _ in records)
        if any((b-a).days < 7 for a, b in zip(days, days[1:])):
            raise ValueError("overlapping station observations")
    return by_station


def recompute_metrics(by_station, start, stop, min_count=100):
    chosen = [[x for day, x in records if start <= day.year <= stop]
              for records in by_station.values()]
    chosen = [rows for rows in chosen if len(rows) >= min_count]
    means = {
        out: math.fsum(math.fsum((x["y"]-x[col])**2 for x in rows)/len(rows)
                      for rows in chosen)/len(chosen)
        for col, out in METRICS.items()
    }
    means.update(postos=len(chosen), semanas=sum(map(len, chosen)),
                 eventos=sum(x["y"] for rows in chosen for x in rows))
    means["ganho"] = means["base"] - means["novo"]
    means["percentual"] = 100 * means["ganho"] / means["base"]
    means["melhores"] = sum(
        math.fsum((x["y"]-x["base"])**2-(x["y"]-x["novo"])**2
                  for x in rows) > 0 for rows in chosen)
    return means


class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with gzip.open(ROOT / "previsoes.csv.gz", "rt", encoding="utf-8", newline="") as f:
            cls.by_station = validate_records(csv.DictReader(f))
        with (ROOT / "resultados.csv").open(encoding="utf-8", newline="") as f:
            cls.expected = {r["teste"]: r for r in csv.DictReader(f)}

    def test_frozen_hashes(self):
        for manifest in ("TRAVA", "MODELO"):
            for line in (ROOT / manifest).read_text().splitlines():
                hash_, path = line.split(maxsplit=1)
                self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), hash_)

    def test_weight_structure(self):
        with (ROOT / "pesos.csv").open(encoding="utf-8", newline="") as f:
            weights = list(csv.DictReader(f))
        terms = ["const", "sin", "cos", "P", "P7", "Q", "Q7", "trend", "dist", "estado"]
        for model, expected in (("base", terms), ("novo", terms + ["extra", "interacao"])):
            rows = [x for x in weights if x["modelo"] == model]
            self.assertEqual([r["termo"] for r in rows], expected)
            self.assertTrue(all(r["alvo"] == "baixa" and r["teste"] == "local" for r in rows))
            self.assertTrue(all(math.isfinite(float(r[k])) for r in rows for k in ("media", "dp", "peso")))
            self.assertTrue(all(float(r["dp"]) > 0 for r in rows))
        self.assertEqual(len(weights), 22)

    def test_fixture_coverage(self):
        self.assertEqual(len(self.by_station), 76)
        self.assertEqual(sum(map(len, self.by_station.values())), 57716)
        self.assertEqual(sum(x["y"] for rows in self.by_station.values() for _, x in rows), 10437)

    def test_result_recomputation(self):
        for label, start, stop, minimum in (
            ("principal", 2000, 2014, 100), ("2000-09", 2000, 2009, 100),
            ("2010-14", 2010, 2014, 100), ("90pct", 2000, 2014, 0.9*(521+260)),
        ):
            with self.subTest(label=label):
                actual = recompute_metrics(self.by_station, start, stop, minimum)
                expected = self.expected[label]
                for name in ("postos", "semanas", "eventos", "melhores"):
                    self.assertEqual(actual[name], int(expected[name]), name)
                for name in (*METRICS.values(), "ganho", "percentual"):
                    self.assertAlmostEqual(actual[name], float(expected[name]), delta=1e-9, msg=name)
        self.assertLess(float(self.expected["principal"]["percentual"]), 0)
        self.assertLess(float(self.expected["principal"]["inf"]), 0)
        self.assertGreater(float(self.expected["principal"]["sup"]), 0)

    def test_duplicate_and_invalid_fixture_controls(self):
        row = dict(zip(FIELDS, ["2000-01-01","A1","0","0","0.2","0.3","0.4"]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate_records([row, dict(row)])
        for bad in ("-0.1", "1.1", "nan", "inf"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    validate_records([dict(row, base=bad)])
        with self.assertRaises(ValueError):
            validate_records([dict(row, y="0.5")])

    def test_historical_verifier(self):
        result = subprocess.run([sys.executable, "-B", "conferir.py"], cwd=ROOT,
                                capture_output=True, text=True, check=True)
        self.assertIn("Previsões e tabelas consistentes", result.stdout)


if __name__ == "__main__":
    unittest.main()
