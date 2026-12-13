import shutil
import tempfile
import unittest

from data.gen_data import generate_dataset
from src.paralel import run_paralel
from src.serial import run_serial


class TestKasus1Telur(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.mkdtemp(prefix="kpt_case1_")
        self.meta = generate_dataset(n=4, seed=12345678, out_dir=self.temp_dir)

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_paralel_equals_serial(self) -> None:
        s_res = run_serial(self.temp_dir)
        p_res = run_paralel(self.temp_dir, workers=2)
        self.assertEqual(s_res["total_detected"], p_res["total_detected"])
        self.assertEqual(s_res["exact_matches"], p_res["exact_matches"])
        self.assertEqual(s_res["cs_pred_counts"], p_res["cs_pred_counts"])
        self.assertEqual(s_res["cek_val"], p_res["cek_val"])
        self.assertEqual(s_res["pred_counts"], p_res["pred_counts"])


if __name__ == "__main__":
    unittest.main()
