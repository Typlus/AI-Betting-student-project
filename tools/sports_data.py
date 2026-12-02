
import csv
from pathlib import Path

from database.database import DatabaseManager


class SportsDataTool:
    def __init__(self, database=None):
        self.database = database or DatabaseManager()
        self.database.initialize_database()

    def import_csv(
        self,
        file_path,
        dataset_name,
        sport,
        season,
        source_name,
        source_url
    ):
        """
        Import historical sports statistics from a CSV file.

        Expected CSV columns:
        entity_type, entity_name, metric, metric_value, unit, event_date
        """

        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"CSV file not found: {file_path}"
            )

        required_columns = {
            "entity_type",
            "entity_name",
            "metric",
            "metric_value"
        }

        # Read and validate CSV rows before saving anything.
        observations = []

        with file_path.open(
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as csv_file:

            reader = csv.DictReader(csv_file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty.")

            missing_columns = required_columns - set(reader.fieldnames)

            if missing_columns:
                raise ValueError(
                    f"Missing CSV columns: {', '.join(sorted(missing_columns))}"
                )

            for row_number, row in enumerate(reader, start=2):
                entity_type = (row.get("entity_type") or "").strip()
                entity_name = (row.get("entity_name") or "").strip()
                metric = (row.get("metric") or "").strip()
                raw_value = (row.get("metric_value") or "").strip()

                if not all([
                    entity_type,
                    entity_name,
                    metric,
                    raw_value
                ]):
                    raise ValueError(
                        f"Missing required value on CSV row {row_number}."
                    )

                try:
                    metric_value = float(raw_value)
                except ValueError:
                    raise ValueError(
                        f"Invalid metric_value on row {row_number}: {raw_value}"
                    )

                if not metric_value == metric_value:
                    raise ValueError(
                        f"Invalid numeric value on row {row_number}."
                    )

                observations.append({
                    "entity_type": entity_type,
                    "entity_name": entity_name,
                    "metric": metric,
                    "metric_value": metric_value,
                    "unit": (row.get("unit") or "").strip() or None,
                    "event_date": (row.get("event_date") or "").strip() or None
                })

        if not observations:
            raise ValueError("CSV contains no observations.")

        # Save source and dataset.
        source_id = self.database.add_source(
            source_name=source_name,
            source_url=source_url
        )

        dataset_id = self.database.add_dataset(
            dataset_name=dataset_name,
            sport=sport,
            season=season
        )

        # Save observations.
        for observation in observations:
            self.database.add_observation(
                dataset_id=dataset_id,
                source_id=source_id,
                entity_type=observation["entity_type"],
                entity_name=observation["entity_name"],
                metric=observation["metric"],
                metric_value=observation["metric_value"],
                unit=observation["unit"],
                season=season,
                event_date=observation["event_date"]
            )

        return {
            "success": True,
            "dataset_id": dataset_id,
            "source_id": source_id,
            "records_imported": len(observations),
            "dataset_name": dataset_name,
            "sport": sport,
            "season": season
        }

