import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from recommendation_engine import recommend, trending_roles

class RecommenderTests(unittest.TestCase):
    def test_returns_top_three(self):
        result = recommend(["Python", "SQL", "Machine Learning"])
        self.assertEqual(len(result), 3)
        self.assertGreaterEqual(result[0]["score"], result[1]["score"])
        self.assertGreaterEqual(result[1]["score"], result[2]["score"])

    def test_requires_three_distinct_skills(self):
        with self.assertRaises(ValueError):
            recommend(["Python", "Python", "SQL"])

    def test_trending_fallback(self):
        result = trending_roles(3)
        self.assertEqual(len(result), 3)
        self.assertIsNone(result[0]["score"])

if __name__ == "__main__":
    unittest.main()
