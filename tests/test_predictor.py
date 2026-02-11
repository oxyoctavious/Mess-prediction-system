import unittest

from predictor import (
    Interaction,
    MessOption,
    MessRecommender,
    UserProfile,
    haversine_km,
    jaccard_similarity,
)


class PredictorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.messes = [
            MessOption(
                mess_id="a",
                name="A Mess",
                cuisines={"veg", "south_indian"},
                avg_monthly_cost=2800,
                latitude=12.93,
                longitude=77.62,
                tags={"home_style", "student_friendly"},
            ),
            MessOption(
                mess_id="b",
                name="B Mess",
                cuisines={"non_veg", "biryani"},
                avg_monthly_cost=4600,
                latitude=13.04,
                longitude=77.59,
                tags={"late_night"},
            ),
        ]
        self.recommender = MessRecommender(self.messes)

    def test_jaccard_similarity(self) -> None:
        score = jaccard_similarity({"veg", "south_indian"}, {"veg", "thali"})
        self.assertAlmostEqual(score, 1 / 3)

    def test_haversine_distance(self) -> None:
        distance = haversine_km(12.93, 77.62, 12.93, 77.62)
        self.assertAlmostEqual(distance, 0.0, places=4)

    def test_recommend_prefers_affordable_nearby_taste_match(self) -> None:
        user = UserProfile(
            preferred_cuisines={"veg", "south_indian"},
            max_monthly_budget=3500,
            latitude=12.93,
            longitude=77.62,
            preferred_tags={"student_friendly"},
            interactions=[Interaction(mess_id="a", rating=4.8)],
        )

        recommendations = self.recommender.recommend(user, top_k=2)
        self.assertEqual(recommendations[0][0].mess_id, "a")
        self.assertGreater(recommendations[0][1], recommendations[1][1])


if __name__ == "__main__":
    unittest.main()
