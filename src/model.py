"""Model utilities for logistic regression workflows."""

from __future__ import annotations

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def train_logistic_regression(X_train, y_train, max_iter: int = 1000):
    """Train and return a logistic regression classifier."""
    model = LogisticRegression(max_iter=max_iter)
    model.fit(X_train, y_train)
    return model


def evaluate_classification_model(model, X_test, y_test):
    """Return common evaluation artifacts for a binary classifier."""
    predictions = model.predict(X_test)
    return {
        "accuracy": accuracy_score(y_test, predictions),
        "confusion_matrix": confusion_matrix(y_test, predictions),
        "classification_report": classification_report(y_test, predictions),
        "predictions": predictions,
    }
