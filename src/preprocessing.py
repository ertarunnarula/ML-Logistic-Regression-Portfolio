"""Shared preprocessing helpers for notebook refactoring."""

from __future__ import annotations

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def split_features_target(df: pd.DataFrame, target_column: str):
    """Return feature matrix X and target vector y."""
    X = df.drop(columns=[target_column])
    y = df[target_column]
    return X, y


def train_test_data(X, y, test_size: float = 0.2, random_state: int = 42):
    """Split data into train and test sets."""
    return train_test_split(X, y, test_size=test_size, random_state=random_state)


def scale_train_test(X_train, X_test):
    """Fit scaler on training data and transform train/test features."""
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, X_test_scaled, scaler
