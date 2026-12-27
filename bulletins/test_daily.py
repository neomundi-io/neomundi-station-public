import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import daily


class TestDaily(unittest.TestCase):
    def setUp(self):
        self.day = "2026-12-26"
        self.key = "ia-services-publics-v1"
        self.raw = dict(schema="station.campagne.journee/1", campagne=self.key,
                        journee=self.day, fuseau="Europe/Paris",
                        totaux=dict(observations=1, mesures=1),
                        observations=[dict(observation_id="id-sentinel", response_text="secret-sentinel",
                                           mesure=dict(status="measured", measurement_id="m-sentinel"))],
                        creneaux=[dict(observations=1, observations_attendues=1, etat="complet")])

    def row(self):
        return daily.extract(self.key, self.day, json.dumps(self.raw).encode(), "a"*40)

    def test_duplicates(self):
        self.raw["observations"] *= 2
        self.raw["totaux"]["observations"] = 2
        with self.assertRaises(ValueError):
            self.row()

    def test_corrupt_count(self):
        self.raw["totaux"]["mesures"] = 2
        with self.assertRaises(ValueError):
            self.row()

    def test_wrong_scope(self):
        self.raw["campagne"] = "other"
        with self.assertRaises(ValueError):
            self.row()

    def test_no_private_fields_or_duplicates(self):
        with TemporaryDirectory() as temp:
            path = Path(temp)
            doc = dict(version=1, day=self.day, archive_commit="a"*40,
                       campaigns=[dict(self.row(), previous=None)], no_archive=[])
            for _ in range(2):
                daily.write(doc, path)
                daily.index(path)
            self.assertEqual(len(json.loads((path/"index.json").read_bytes())["issues"]), 1)
            for f in path.rglob("*"):
                if f.is_file():
                    self.assertNotIn(b"sentinel", f.read_bytes())
            with self.assertRaises(ValueError):
                daily.write(dict(doc, archive_commit="b"*40), path)

    def test_incomplete_even_with_equal_counts(self):
        key = "octopus-obs-1"
        raw = dict(campagne=key, journee=self.day, fuseau="UTC", etat="Incomplet",
                   series_absentes=[], totaux=dict(observations=2, mesures=2),
                   series=dict(a=dict(observations=2, mesures=2, attendues=2),
                               b=dict(observations=0, mesures=0, attendues=2)))
        row = daily.extract(key, self.day, json.dumps(raw).encode(), "a"*40)
        self.assertTrue(row["incomplete"])
        self.assertEqual(row["empty_series"], 1)

    def test_unclosed(self):
        with self.assertRaises(ValueError):
            daily.collect("2999-01-01", "a"*40)


if __name__ == "__main__":
    unittest.main()
