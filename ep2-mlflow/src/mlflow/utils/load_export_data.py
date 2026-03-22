import pandas as pd
import os
from sklearn.datasets import load_diabetes


def load_export_data(data_directory_path: str, data_filename: str, data_full_path: str):

    # Load the diabetes dataset
    diabetes_sklearn = load_diabetes()

    # Convert the dataset to a DataFrame
    diabetes_df = pd.DataFrame(
        data=diabetes_sklearn.data, columns=diabetes_sklearn.feature_names
    )

    # Add target variable to the DataFrame
    diabetes_df["target"] = diabetes_sklearn.target
    os.makedirs(data_directory_path, exist_ok=True)
    diabetes_df.to_csv(data_full_path, index=False)

    print(diabetes_df.head())

    # Print the shape of the feature matrix and target vector
    print("Shape of Sklearn Diabetes Data:", diabetes_df.shape)
