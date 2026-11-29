
# models = [
#     {"name": "Model_A", "accuracy": 0.92, "latency": 120},
#     {"name": "Model_B", "accuracy": 1.20, "latency": 100},
#     {"name": "", "accuracy": 0.85, "latency": -5},
#     {"name": "Model_D", "accuracy": 0.98, "latency": 150}
# ]


# def is_eligible(model):
#     errors = []

#     if not model["name"]:
#         errors.append("name should not be empty")

#     if not (0 < model["accuracy"] <= 1):
#         errors.append("accuracy must be greater than 0 and at most 1")
#     elif model["accuracy"] < 0.90:
#         errors.append("accuracy must be at least 0.90")

#     if model["latency"] < 0 or model["latency"] > 200:
#         errors.append("latency must be between 0  to 200")

#     return errors


# def evaluate_model(model):
#     errors = is_eligible(model)
#     return {
#         "name": model["name"],
#         "passed": len(errors) == 0,
#         "errors": errors
#     }


# def evaluate_models(models):
#     results = []

#     for model in models:
#         results.append(evaluate_model(model))

#     return results


# def select_release_candidate(models):
#     eligible_models = []

#     for model in models:
#         if is_eligible(model) == []:
#             eligible_models.append(model)

#     if not eligible_models:
#         print("No eligible release candidate found.")
#         return None

#     best_model = max(
#         eligible_models,
#         key=lambda model: model["accuracy"]
#     )

#     print(f'{best_model["name"]} is the release candidate.')

#     for model in models:
#         if model is best_model:
#             continue

#         errors = is_eligible(model)

#         if errors:
#             name = model["name"] or "Model_C"
#             print(f'{name} failed its tests: {", ".join(errors)}')
#         else:
#             print(f'{model["name"]} passed, but was not selected.')

#     return best_model

# if __name__ == "__main__":
#     report = evaluate_models(models)

#     for item in report:
#         print(item)

#     print("\nRelease report:")
#     candidate = select_release_candidate(models)


# #most frequent number

# numbers = [4,2,4,3,2,4,5,2,2]
# def most_frequent_number(numbers):
#     counts={}
#     for num in numbers:
#         if num in counts:
#             counts[num]+=1
#         else:
#             counts[num]=1

#     highest=0
#     result = None
#     for num, count in counts.items():
#         if count > highest:
#             highest = count
#             result = num

#     return result

# final = most_frequent_number(numbers)
# print(final)



# import json
# from pathlib import Path


# CONFIG_PATH = Path(__file__).with_name("config.json")


# def load_config():
#     with CONFIG_PATH.open("r", encoding="utf-8") as file:
#         return json.load(file)


# CONFIG = load_config()
# EVALUATION_CONFIG = CONFIG["evaluation"]
# RELEASE_CONFIG = CONFIG["release"]


# models = [
#     {"name": "Model_A", "accuracy": 0.92, "latency": 120},
#     {"name": "Model_B", "accuracy": 1.20, "latency": 100},
#     {"name": "", "accuracy": 0.85, "latency": -5},
#     {"name": "Model_D", "accuracy": 0.98, "latency": 150}
# ]


# def is_eligible(model):
#     errors = []

#     if not isinstance(model.get("name"), str) or not model["name"].strip():
#         errors.append("name should not be empty")

#     accuracy = model.get("accuracy")
#     latency = model.get("latency")

#     if (
#         isinstance(accuracy, bool)
#         or not isinstance(accuracy, (int, float))
#         or not 0 <= accuracy <= 1
#     ):
#         errors.append("accuracy must be greater than 0 and at most 1")
#     else:
#         if (
#             EVALUATION_CONFIG["accuracy_must_be_greater_than_zero"]
#             and accuracy <= 0
#         ):
#             errors.append("accuracy must be greater than 0")
#         elif accuracy < EVALUATION_CONFIG["minimum_accuracy"]:
#             errors.append(
#                 f"accuracy must be at least "
#                 f'{EVALUATION_CONFIG["minimum_accuracy"]}'
#             )
 
#     if (
#         isinstance(latency, bool)
#         or not isinstance(latency, (int, float))
#         or not EVALUATION_CONFIG["minimum_latency"]
#         <= latency
#         <= EVALUATION_CONFIG["maximum_latency"]
#     ):
#         errors.append(
#             f"latency must be between "
#             f'{EVALUATION_CONFIG["minimum_latency"]} and '
#             f'{EVALUATION_CONFIG["maximum_latency"]}'
#         )

#     return errors


# def evaluate_model(model):
#     errors = is_eligible(model)

#     return {
#         "name": model.get("name", ""),
#         "passed": len(errors) == 0,
#         "errors": errors
#     }


# def evaluate_models(models):
#     return [evaluate_model(model) for model in models]


# def select_release_candidate(models):
#     eligible_models = [
#         model for model in models if not is_eligible(model)
#     ]

#     if not eligible_models:
#         print("No eligible release candidate found.")
#         return None

#     selection_metric = RELEASE_CONFIG["selection_metric"]

#     best_model = max(
#         eligible_models,
#         key=lambda model: model[selection_metric]
#     )

#     print(f'{best_model["name"]} is the release candidate.')

#     for model in models:
#         if model is best_model:
#             continue

#         errors = is_eligible(model)

#         if errors:
#             name = model.get("name") or "Unnamed model"
#             print(f'{name} failed its tests: {", ".join(errors)}')
#         else:
#             print(f'{model["name"]} passed, but was not selected.')

#     return best_model


# if __name__ == "__main__":
#     report = evaluate_models(models)

#     print("Evaluation report:")
#     for item in report:
#         print(item)

#     print("\nRelease report:")
#     candidate = select_release_candidate(models)






### with envs

import os
import json
import math
import logging
import sys
from pathlib import Path


# --------------------------------------------------
# 1. Logging configuration
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("evaluation.log"),
        logging.StreamHandler()
    ]
)


# --------------------------------------------------
# 2. Configuration file path
# --------------------------------------------------

CONFIG_PATH = Path(__file__).with_name("config.json")


# --------------------------------------------------
# 3. Load and validate configuration
# --------------------------------------------------

def load_config():

    # Load default configuration from JSON
    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = json.load(file)

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a JSON object")

    evaluation = config["evaluation"]
    release = config["release"]

    if not isinstance(evaluation, dict):
        raise ValueError("Evaluation configuration must be an object")

    if not isinstance(release, dict):
        raise ValueError("Release configuration must be an object")

    # Read environment variables
    min_accuracy = os.getenv("MIN_ACCURACY")
    max_latency = os.getenv("MAX_LATENCY_MS")

    # Override JSON values if environment variables exist
    if min_accuracy is not None:
        try:
            evaluation["minimum_accuracy"] = float(min_accuracy)
        except ValueError:
            raise ValueError("MIN_ACCURACY must be a valid number")

    if max_latency is not None:
        try:
            evaluation["maximum_latency"] = int(max_latency)
        except ValueError:
            raise ValueError("MAX_LATENCY_MS must be a valid integer")

    # Extract configuration values
    accuracy = evaluation["minimum_accuracy"]
    min_latency = evaluation["minimum_latency"]
    max_latency = evaluation["maximum_latency"]

    # Validate minimum accuracy
    if (
        isinstance(accuracy, bool)
        or not isinstance(accuracy, (int, float))
        or not math.isfinite(accuracy)
        or not 0 <= accuracy <= 1
    ):
        raise ValueError(
            "Minimum accuracy must be a number between 0 and 1"
        )

    # Validate minimum latency
    if (
        isinstance(min_latency, bool)
        or not isinstance(min_latency, int)
        or min_latency < 0
    ):
        raise ValueError("Minimum latency must be a non-negative integer")

    # Validate maximum latency
    if (
        isinstance(max_latency, bool)
        or not isinstance(max_latency, int)
        or max_latency < 0
    ):
        raise ValueError("Maximum latency must be a non-negative integer")

    if min_latency > max_latency:
        raise ValueError(
            "Minimum latency cannot be greater than maximum latency"
        )

    # Validate accuracy configuration
    if not isinstance(
        evaluation["accuracy_must_be_greater_than_zero"], bool
    ):
        raise ValueError(
            "accuracy_must_be_greater_than_zero must be True or False"
        )

    # Validate release configuration
    if release["selection_metric"] != "accuracy":
        raise ValueError("Unsupported selection metric")

    logging.info("Configuration loaded successfully")
    logging.info("Minimum accuracy: %s", accuracy)
    logging.info("Maximum latency: %s ms", max_latency)

    return config


# --------------------------------------------------
# 4. Model data
# --------------------------------------------------

models = [
    {"name": "Model_A", "accuracy": 0.92, "latency": 120},
    {"name": "Model_B", "accuracy": 1.20, "latency": 100},
    {"name": "Model_C", "accuracy": 0.85, "latency": 250},
    {"name": "Model_D", "accuracy": 0.98, "latency": 150}
]


# --------------------------------------------------
# 5. Evaluate individual models
# --------------------------------------------------

def evaluate_model(model, evaluation_config):

    errors = []

    name = model.get("name")
    accuracy = model.get("accuracy")
    latency = model.get("latency")

    if not isinstance(name, str) or not name.strip():
        errors.append("Name is empty")

    if (
        isinstance(accuracy, bool)
        or not isinstance(accuracy, (int, float))
        or not math.isfinite(accuracy)
        or not 0 <= accuracy <= 1
    ):
        errors.append("Accuracy must be between 0 and 1")

    else:
        if (
            evaluation_config["accuracy_must_be_greater_than_zero"]
            and accuracy <= 0
        ):
            errors.append("Accuracy must be greater than zero")

        elif accuracy < evaluation_config["minimum_accuracy"]:
            errors.append("Accuracy is below the minimum")

    if (
        isinstance(latency, bool)
        or not isinstance(latency, (int, float))
        or not math.isfinite(latency)
    ):
        errors.append("Latency must be numeric")

    elif not (
        evaluation_config["minimum_latency"]
        <= latency
        <= evaluation_config["maximum_latency"]
    ):
        errors.append("Latency is outside the allowed range")

    return errors


# --------------------------------------------------
# 6. Main application
# --------------------------------------------------

def main():

    logging.info("Model evaluation started")

    # Load configuration
    config = load_config()

    evaluation_config = config["evaluation"]
    release_config = config["release"]

    eligible_models = []

    # Evaluate every model
    for model in models:

        errors = evaluate_model(model, evaluation_config)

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

    # Check eligible models
    if not eligible_models:
        logging.error("No eligible release candidate found")
        return 1

    # Select best model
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


# --------------------------------------------------
# 7. Application entry point
# --------------------------------------------------

if __name__ == "__main__":

    try:
        exit_code = main()

    except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError) as error:
        logging.error("Application error: %s", error)
        exit_code = 1

    sys.exit(exit_code)
