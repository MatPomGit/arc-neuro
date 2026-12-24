import unittest
from qualify_stimuli import summarize, contrasts


class SyntheticTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(assessor_id=f"A{d}{r}", family="F01",
                          diagnosticity=d, rhetoric=r,
                          persuasion=3+r+d*r, clarity=5)
                     for d in (0, 1) for r in (0, 1)]

    def test_known_contrasts(self):
        out = summarize(self.rows)
        self.assertEqual(out["persuasion"]["rhetoric"], 1.5)
        self.assertEqual(out["persuasion"]["diagnosticity"], 0.5)
        self.assertEqual(out["persuasion"]["interaction"], 1)
        self.assertEqual(out["clarity"]["rhetoric"], 0)
        self.assertEqual(out["qualification"], "NOT_EVALUATED")

    def test_unequal_counts(self):
        self.assertEqual(contrasts(self.rows, "persuasion")["rhetoric"],
                         contrasts(self.rows + [self.rows[0]]*10, "persuasion")["rhetoric"])

    def test_missing_cell(self):
        with self.assertRaises(ValueError):
            summarize(self.rows[:-1])

    def test_invalid_rating(self):
        self.rows[0]["clarity"] = 8
        with self.assertRaises(ValueError):
            summarize(self.rows)

    def test_assignment_duplicate_and_cross_variant(self):
        for other in (self.rows[0], dict(self.rows[1],
                                       assessor_id=self.rows[0]["assessor_id"])):
            with self.assertRaisesRegex(ValueError, "more than one version"):
                summarize(self.rows + [other])

    def test_assignment_missing_rating_still_counts(self):
        missing = dict(self.rows[0], persuasion=None, clarity=None)
        with self.assertRaisesRegex(ValueError, "more than one version"):
            summarize(self.rows + [missing])

    def test_invalid_assignment(self):
        for changes in ({"family": "F49"}, {"assessor_id": ""},
                        {"assessor_id": " A "}, {"diagnosticity": True}):
            bad = [dict(self.rows[0], **changes)] + self.rows[1:]
            with self.assertRaises(ValueError):
                summarize(bad)

    def test_same_assessor_distinct_family(self):
        extra = dict(self.rows[0], family="F02")
        self.assertEqual(summarize(self.rows + [extra])["qualification"],
                         "NOT_EVALUATED")


if __name__ == "__main__":
    unittest.main()
