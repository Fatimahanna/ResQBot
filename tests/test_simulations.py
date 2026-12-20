import unittest
from unittest.mock import patch
import numpy as np

from src.utils.simulation import DisasterSceneSimulator


class TestSimulation(unittest.TestCase):

    def setUp(self):
        self.simulator = DisasterSceneSimulator({})

        self.background = np.zeros((480, 640, 3), dtype=np.uint8)
        self.human_template = np.zeros((100, 100, 4), dtype=np.uint8)

        self.simulator.background_images = [self.background]
        self.simulator.human_templates = [self.human_template]

    @patch("src.utils.simulation.np.random.choice")
    def test_scene_generation_with_human(self, mock_choice):
        mock_choice.side_effect = lambda items: items[0]

        scene, has_human = self.simulator.generate_scene(with_human=True)

        self.assertIs(scene, self.background)
        self.assertTrue(has_human)
        self.assertEqual(mock_choice.call_count, 2)

    @patch("src.utils.simulation.np.random.choice")
    def test_scene_generation_without_human(self, mock_choice):
        mock_choice.side_effect = lambda items: items[0]

        scene, has_human = self.simulator.generate_scene(with_human=False)

        self.assertIs(scene, self.background)
        self.assertFalse(has_human)
        self.assertEqual(mock_choice.call_count, 1)


if __name__ == "__main__":
    unittest.main()