import math
from database.database import DatabaseManager


class EvaluationTool:

    def __init__(self, database=None):
        self.database = database or DatabaseManager()
        self.database.initialize_database()

    def evaluate_predictions(
        self,
        predictions,
        evaluation_name="Sports Statistics Evaluation"
    ):
        """
        Compare predicted numerical values against
        verified actual values.

        Each prediction must contain:
        entity_name, metric, predicted_value, actual_value
        """

        if not predictions:
            raise ValueError("No predictions were provided.")

        validated_predictions = []

        # Validate all predictions before saving.
        for index, prediction in enumerate(predictions):

            required_fields = [
                "entity_name",
                "metric",
                "predicted_value",
                "actual_value"
            ]

            for field in required_fields:
                if field not in prediction:
                    raise ValueError(
                        f"Prediction {index + 1} is missing '{field}'."
                    )

            entity_name = str(
                prediction["entity_name"]
            ).strip()

            metric = str(
                prediction["metric"]
            ).strip()

            if not entity_name or not metric:
                raise ValueError(
                    f"Prediction {index + 1} has an empty entity or metric."
                )

            try:
                predicted = float(prediction["predicted_value"])
                actual = float(prediction["actual_value"])
            except (TypeError, ValueError):
                raise ValueError(
                    f"Prediction {index + 1} contains invalid numbers."
                )

            if not math.isfinite(predicted) or not math.isfinite(actual):
                raise ValueError(
                    f"Prediction {index + 1} contains a non-finite number."
                )

            validated_predictions.append({
                "entity_name": entity_name,
                "metric": metric,
                "predicted_value": predicted,
                "actual_value": actual
            })

        # Calculate evaluation metrics.
        errors = []
        exact_matches = 0

        for prediction in validated_predictions:

            predicted = prediction["predicted_value"]
            actual = prediction["actual_value"]

            error = predicted - actual
            absolute_error = abs(error)

            errors.append(error)

            if predicted == actual:
                exact_matches += 1

            # Save individual evaluation.
            self.database.add_evaluation(
                evaluation_name=evaluation_name,
                entity_name=prediction["entity_name"],
                metric=prediction["metric"],
                predicted_value=predicted,
                actual_value=actual,
                absolute_error=absolute_error
            )

        count = len(errors)

        mae = sum(abs(error) for error in errors) / count

        rmse = math.sqrt(
            sum(error ** 2 for error in errors) / count
        )

        mean_error = sum(errors) / count

        exact_match_rate = (exact_matches / count) * 100

        return {
            "success": True,
            "evaluation_name": evaluation_name,
            "predictions_evaluated": count,
            "mae": round(mae, 2),
            "rmse": round(rmse, 2),
            "mean_error": round(mean_error, 2),
            "exact_matches": exact_matches,
            "exact_match_rate": round(exact_match_rate, 2)
        }

    def get_evaluation_history(self):
        """Retrieve previous evaluation records."""

        return self.database.get_evaluations()
