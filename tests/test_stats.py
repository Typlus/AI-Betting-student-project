
from tools.stats_tool import StatisticsTool


def main():
    tool = StatisticsTool()

    print("\n--- TEAM A STATISTICS ---")

    result = tool.get_entity_statistics("Team A")
    print(result)

    print("\n--- TEAM A WIN PERCENTAGE ---")

    result = tool.calculate_win_percentage("Team A")
    print(result)

    print("\n--- TEAM COMPARISON ---")

    result = tool.compare_entities(
        entity_a="Team A",
        entity_b="Team B",
        metric="wins"
    )
    print(result)

    print("\n--- TEAM A SEASON COMPARISON ---")

    result = tool.compare_seasons(
        entity_name="Team A",
        metric="wins"
    )
    print(result)


if __name__ == "__main__":
    main()
