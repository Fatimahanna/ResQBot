import json
import unittest
from pathlib import Path


class TestThermalModelArtifacts(unittest.TestCase):

    def setUp(self):
        self.thermal_dir = Path("data/models/thermal")

    def test_required_artifacts_exist(self):
        required_files = [
            "thermal_head.pt",
            "metrics.json",
            "val_logits.npz"
        ]

        for filename in required_files:
            with self.subTest(filename=filename):
                self.assertTrue(
                    (self.thermal_dir / filename).is_file(),
                    f"Missing thermal artifact: {filename}"
                )

    def test_metrics_structure(self):
        metrics_path = self.thermal_dir / "metrics.json"

        with metrics_path.open("r", encoding="utf-8") as file:
            metrics = json.load(file)

        expected_classes = [
            "animal",
            "background",
            "cool",
            "hot",
            "human",
            "machinery"
        ]

        self.assertAlmostEqual(
            metrics["accuracy"], 0.5593023255813954
        )

        self.assertEqual(metrics["classes"], expected_classes)

        self.assertEqual(
            len(metrics["confusion_matrix"]),
            len(expected_classes)
        )

        for row in metrics["confusion_matrix"]:
            self.assertEqual(len(row), len(expected_classes))

        for class_name in expected_classes:
            self.assertIn(class_name, metrics["report"])


if __name__ == "__main__":
    unittest.main()