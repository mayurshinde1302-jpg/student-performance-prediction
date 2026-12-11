from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

DATA_PATH = Path("data/student_performance.csv")
FEATURES = ["study_hours", "attendance"]
TARGET = "passed"


def load_dataset():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
    return pd.read_csv(DATA_PATH)


def train_model(data):
    x = data[FEATURES]
    y = data[TARGET]
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.25, random_state=42, stratify=y
    )
    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)
    return model, accuracy


def predict_student(model, study_hours, attendance):
    sample = pd.DataFrame(
        [{"study_hours": study_hours, "attendance": attendance}]
    )
    return int(model.predict(sample)[0])


def main():
    data = load_dataset()
    model, accuracy = train_model(data)
    print(f"Rows in dataset: {len(data)}")
    print(f"Model accuracy on test split: {accuracy:.2%}")

    result = predict_student(model, study_hours=5, attendance=85)
    label = "Likely to pass" if result == 1 else "May need more support"
    print(f"Example prediction (5 study hours, 85% attendance): {label}")


if __name__ == "__main__":
    main()
