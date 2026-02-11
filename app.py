from predictor import Interaction, MessOption, MessRecommender, UserProfile


def build_sample_recommender() -> MessRecommender:
    messes = [
        MessOption(
            mess_id="m1",
            name="Annapurna Meals",
            cuisines={"north_indian", "thali", "veg"},
            avg_monthly_cost=3200,
            latitude=12.9716,
            longitude=77.5946,
            tags={"home_style", "subscription"},
        ),
        MessOption(
            mess_id="m2",
            name="Spice Route Kitchen",
            cuisines={"south_indian", "non_veg", "biryani"},
            avg_monthly_cost=4200,
            latitude=12.9352,
            longitude=77.6245,
            tags={"late_night", "weekly_menu"},
        ),
        MessOption(
            mess_id="m3",
            name="Budget Bites Mess",
            cuisines={"south_indian", "veg", "tiffin"},
            avg_monthly_cost=2600,
            latitude=12.9279,
            longitude=77.6271,
            tags={"student_friendly", "quick_service"},
        ),
        MessOption(
            mess_id="m4",
            name="Protein Plate Hub",
            cuisines={"non_veg", "keto", "high_protein"},
            avg_monthly_cost=5000,
            latitude=12.9994,
            longitude=77.6958,
            tags={"fitness", "custom_meals"},
        ),
        MessOption(
            mess_id="m5",
            name="Grandma's Tiffin",
            cuisines={"veg", "home_food", "south_indian"},
            avg_monthly_cost=3000,
            latitude=12.9081,
            longitude=77.6476,
            tags={"home_style", "eco_packaging"},
        ),
    ]

    return MessRecommender(messes)


def main() -> None:
    recommender = build_sample_recommender()
    user = UserProfile(
        preferred_cuisines={"south_indian", "veg", "home_food"},
        max_monthly_budget=3500,
        latitude=12.9300,
        longitude=77.6200,
        preferred_tags={"home_style", "student_friendly"},
        interactions=[
            Interaction(mess_id="m3", rating=4.5),
            Interaction(mess_id="m1", rating=3.8),
            Interaction(mess_id="m3", rating=4.0),
        ],
    )

    print("Top recommendations for the user:\n")
    for rank, (mess, score) in enumerate(recommender.recommend(user, top_k=3), start=1):
        print(
            f"{rank}. {mess.name} | Score: {score:.3f} | "
            f"Cost: ₹{mess.avg_monthly_cost}/month"
        )


if __name__ == "__main__":
    main()
