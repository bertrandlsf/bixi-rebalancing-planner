"""Lance toutes les étapes du pipeline dans l'ordre (étapes à venir : S2 et S3)."""

PIPELINE_STEPS = (
    "download_trips",
    "build_trip_table",
    "build_station_table",
    "build_hourly_flows",
    "train_forecast",
    "evaluate_forecast",
    "export_flow_table",
)


def run_pipeline() -> None:
    for step_name in PIPELINE_STEPS:
        print(f"{step_name} : à venir")


if __name__ == "__main__":
    run_pipeline()
