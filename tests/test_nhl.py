import unittest
from unittest.mock import patch

from src.nhl.nhlscoring import NHLScoring


class TestNHLScoring(unittest.TestCase):
    @patch.object(NHLScoring, "_get_franchises", return_value={"TBL": 31})
    def test_franchise_cayenne_order(self, mock_franchises):
        scoring = NHLScoring()

        exp = scoring._create_cayenne_exp("tbl")

        self.assertEqual(
            exp,
            "franchiseId=31 and gameTypeId=2 "
            f"and seasonId<={scoring.season} and seasonId>={scoring.season}",
        )

    @patch.object(NHLScoring, "_get_franchises", return_value={})
    def test_nationality_cayenne_order(self, mock_franchises):
        scoring = NHLScoring()

        exp = scoring._create_cayenne_exp("can")

        self.assertEqual(
            exp,
            f'gameTypeId=2 and nationalityCode="CAN" '
            f"and seasonId<={scoring.season} and seasonId>={scoring.season}",
        )


if __name__ == "__main__":
    unittest.main()
