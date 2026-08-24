import pandas as pd
import joblib

FEATURE_RANGES = {
    "population_density": (0, 100),
    "traffic_density": (0, 100),
    "average_speed": (0, 150),
    "noise_level": (0, 150),
    "air_quality_index": (0, 500),
    "pedestrian_activity": (0, 100),
    "public_transport_usage": (0, 100),
    "commercial_activity": (0, 100),
    "green_space_ratio": (0, 100),
    "parking_pressure": (0, 100)
}

def get_number(feature_name):

    min_value, max_value = FEATURE_RANGES[feature_name]

    while True:

        try:
            value = float(input(f"{feature_name}: "))

            if value < min_value or value > max_value:
                print(
                    f"Please enter a value between "
                    f"{min_value} and {max_value}."
                )
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number.")

def get_user_input():
    print("\nEnter Urban Area Information: \n")

    data = {}

    for feature in FEATURE_RANGES:
        data[feature] = get_number(feature)

    df = pd.DataFrame([data])
    return df


def predict_cluster(user_data, model_path="model.pkl"):
    # Load trained pipeline
    model = joblib.load(model_path)

    # Predict cluster
    cluster = model.predict(user_data)[0]

    return cluster

def get_category(cluster):
    categories = {
        0: "Highly Congested Urban Area",
        1: "Moderately Active Urban Area",
        2: "High-Activity Urban Area",
        3: "Green Low-Traffic Area"
    }
    return categories.get(cluster, "Unknown Category")


def predict_user_area():
    # Get input
    user_data = get_user_input()

    # Predict cluster
    cluster = predict_cluster(user_data)

    # Get category
    category = get_category(cluster)

    return user_data, cluster, category