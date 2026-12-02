
from tools.evaluation import EvaluationTool


def main():

    tool = EvaluationTool()

    # Dummy predictions for testing.
    predictions = [
        {
            "entity_name": "Team A",
            "metric": "wins",
            "predicted_value": 42,
            "actual_value": 40
        },
        {
            "entity_name": "Team B",
            "metric": "wins",
            "predicted_value": 38,
            "actual_value": 39
        },
        {
            "entity_name": "Team C",
            "metric": "wins",
            "predicted_value": 35,
            "actual_value": 35
        }
    ]

    print("\n--- EVALUATION RESULTS ---")

    result = tool.evaluate_predictions(
        predictions,
        evaluation_name="Sample Team Wins Evaluation"
    )

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n--- EVALUATION HISTORY ---")

    history = tool.get_evaluation_history()

    for record in history:
        print(record)


if __name__ == "__main__":
    main()
