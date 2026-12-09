from recommendation_engine import recommend

if __name__ == "__main__":
    print("AI-Based Tech Stack Recommender")
    raw = input("Enter at least 3 skills, separated by commas: ")
    try:
        results = recommend(raw.split(","), top_n=3)
        print("\nTop recommendations:")
        for i, item in enumerate(results, 1):
            print(f"{i}. {item['job_role']} — {item['match_percent']}% match")
            print("   " + item["description"])
    except ValueError as error:
        print("Input error:", error)
