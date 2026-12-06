import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.wqmis_mapper import WQ6_COLUMNS, build_wqmis_risk_data


class TestWQMISMapper(unittest.TestCase):

    def test_mapper_output(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_file = Path(temp_dir) / "sample_wqmis.csv"
            output_file = Path(temp_dir) / "test_wqmis_risk.csv"

            data = {
                "State": ["UP", "UP", "UP"],
            }

            for col in WQ6_COLUMNS:
                data[col] = [0, 0, 0]

            data["PH"] = [0, 2, 4]
            data["TDS"] = [0, 3, 6]

            pd.DataFrame(data).to_csv(input_file, index=False)

            df = build_wqmis_risk_data(input_file, output_file)

            self.assertEqual(len(df), 3)
            self.assertEqual(
                df["contamination_burden"].tolist(),
                [0, 5, 10],
            )
            self.assertEqual(
                df["water_contamination_rate"].tolist(),
                [0.0, 0.5, 1.0],
            )

            self.assertTrue(output_file.exists())
            self.assertTrue((df["rainfall_7d"] == 0).all())
            self.assertTrue((df["groundwater_stress"] == 0).all())
            self.assertTrue((df["population"] == 0).all())
            self.assertTrue((df["water_tests"] == 0).all())
            self.assertTrue((df["contaminated_tests"] == 0).all())


if __name__ == "__main__":
    unittest.main()
