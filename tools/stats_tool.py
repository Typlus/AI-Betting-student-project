
from database.database import DatabaseManager


class StatisticsTool:
    def __init__(self, database=None):
        self.database = database or DatabaseManager()
        self.database.initialize_database()

    def get_entity_statistics(self, entity_name):
        """
        Retrieve all stored statistics for a team or player.
        """
        observations = self.database.get_observations(entity_name)

        if not observations:
            return {
                "success": False,
                "message": f"No statistics found for {entity_name}."
            }

        return {
            "success": True,
            "entity": entity_name,
            "total_records": len(observations),
            "statistics": observations
        }

    def calculate_average(self, entity_name, metric):
        """
        Calculate the average value of a particular metric.
        """
        observations = self.database.get_observations(entity_name)

        values = [
            observation["metric_value"]
            for observation in observations
            if observation["metric"].lower() == metric.lower()
        ]

        if not values:
            return {
                "success": False,
                "message": f"No '{metric}' records found for {entity_name}."
            }

        average = sum(values) / len(values)

        return {
            "success": True,
            "entity": entity_name,
            "metric": metric,
            "average": round(average, 2),
            "records_used": len(values)
        }

    def calculate_win_percentage(self, entity_name):
        """
        Calculate win percentage using stored wins and losses.
        """
        observations = self.database.get_observations(entity_name)

        wins = sum(
            observation["metric_value"]
            for observation in observations
            if observation["metric"].lower() == "wins"
        )

        losses = sum(
            observation["metric_value"]
            for observation in observations
            if observation["metric"].lower() == "losses"
        )

        total_games = wins + losses

        if total_games <= 0:
            return {
                "success": False,
                "message": f"No valid win/loss records found for {entity_name}."
            }

        percentage = (wins / total_games) * 100

        return {
            "success": True,
            "entity": entity_name,
            "wins": wins,
            "losses": losses,
            "win_percentage": round(percentage, 2)
        }

    def compare_entities(self, entity_a, entity_b, metric):
        """
        Compare a metric between two teams or players.
        """
        result_a = self.calculate_average(entity_a, metric)
        result_b = self.calculate_average(entity_b, metric)

        if not result_a["success"]:
            return result_a

        if not result_b["success"]:
            return result_b

        difference = (
            result_a["average"] - result_b["average"]
        )

        return {
            "success": True,
            "metric": metric,
            "entity_a": entity_a,
            "entity_a_average": result_a["average"],
            "entity_b": entity_b,
            "entity_b_average": result_b["average"],
            "difference": round(difference, 2)
        }

    def compare_seasons(self, entity_name, metric):
        """
        Compare a metric across seasons for one entity.
        """
        observations = self.database.get_observations(entity_name)

        season_values = {}

        for observation in observations:
            if observation["metric"].lower() != metric.lower():
                continue

            season = observation["season"]

            if not season:
                continue

            season_values.setdefault(season, []).append(
                observation["metric_value"]
            )

        if len(season_values) < 2:
            return {
                "success": False,
                "message": "At least two seasons are required."
            }

        averages = {
            season: round(sum(values) / len(values), 2)
            for season, values in season_values.items()
        }

        ordered_seasons = sorted(averages)

        first_season = ordered_seasons[0]
        latest_season = ordered_seasons[-1]

        change = (
            averages[latest_season] - averages[first_season]
        )

        return {
            "success": True,
            "entity": entity_name,
            "metric": metric,
            "season_averages": averages,
            "first_season": first_season,
            "latest_season": latest_season,
            "change": round(change, 2)
        }
