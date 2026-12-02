
from tools.sports_data import SportsDataTool


def main():
    tool = SportsDataTool()

    result = tool.import_csv(
        file_path="data/sample_sports_data.csv",
        dataset_name="Sample Basketball Statistics",
        sport="Basketball",
        season="2025",
        source_name="Local Test CSV",
        source_url="local://sample_sports_data.csv"
    )

    print("\n--- IMPORT RESULT ---")
    print(result)

    print("\n--- DATABASE OBSERVATIONS ---")

    observations = tool.database.get_observations("Team A")

    for observation in observations:
        print(observation)


if __name__ == "__main__":
    main()
