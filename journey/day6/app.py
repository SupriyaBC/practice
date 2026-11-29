import json
import logging
import sys
from pathlib import Path

logging.basicConfig(
    level = logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("evaluation.log"),
        logging.StreamHandler()
    ]

)

CONFIG_PATH = Path(__file__).with_name("config.json")

with CONFIG_PATH.open("r", encoding="utf-8")as file:
    config = json.load(file)


evaluation_config = config["evaluation"]
release_config = config["release"]


# 3. Sample model records
models = [
    {"name": "Model_A", "accuracy": 0.92, "latency": 120},
    {"name": "Model_B", "accuracy": 1.20, "latency": 100},
    {"name": "Model_C", "accuracy": 0.85, "latency": 250},
    {"name": "Model_D", "accuracy": 0.98, "latency": 150}
]


# 4. Evaluate one model
def evaluate_model(model):
    errors = []

    if not model["name"]:
        errors.append("Name is empty")

    accuracy = model["accuracy"]
    latency = model["latency"]

    if not 0 <= accuracy <= 1:
        errors.append("Accuracy must be between 0 and 1")
    elif (
        evaluation_config["accuracy_must_be_greater_than_zero"]
        and accuracy <= 0
    ):
        errors.append("Accuracy must be greater than zero")
    elif accuracy < evaluation_config["minimum_accuracy"]:
        errors.append("Accuracy is below the minimum")

    if not (
        evaluation_config["minimum_latency"]
        <= latency
        <= evaluation_config["maximum_latency"]
    ):
        errors.append("Latency is outside the allowed range")

    return errors

def main():
    logging.info("model evaluation started")
    eligible_models = []

    for model in models:
        errors = evaluate_model(model)
        if errors:
            logging.warning(
                "%s FAILED: %s",
                model["name"],
                ", ".join(errors)
            )
        else:
            logging.info(
                "%s PASSED: accuracy=%s, latency=%s ms",
                model["name"],
                model["accuracy"],
                model["latency"]
            )
            eligible_models.append(model)
    if not eligible_models:
        logging.error("No eligible release candidate found")
        return 1
    
    metric = release_config["selection_metric"]
    best_model = max(
        eligible_models,
        key=lambda model: model[metric]
    )

    logging.info(
        "Release candidate selected: %s",
        best_model["name"]
    )

    logging.info("Model evaluation completed")
    return 0


# 7. Start the application and exit
if __name__ == "__main__":
    try:
        exit_code = main()
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as error:
        logging.error("Application configuration error: %s", error)
        exit_code = 1

    sys.exit(exit_code)


