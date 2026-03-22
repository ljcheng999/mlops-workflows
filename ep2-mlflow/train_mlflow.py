# import mlflow, os

# from dotenv import load_dotenv
# from sklearn.datasets import load_diabetes


# if __name__ == "__main__":
#     load_dotenv()
#     tracking_uri = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:8081")
#     mlflow.set_tracking_uri(tracking_uri)
#     mlflow.set_experiment("Diabetes_ElasticNet_v1")

#     data_path = "data/diabetes.csv"
#     if not os.path.exists(data_path):


#     # Load the diabetes dataset
#     diabetes_sklearn = load_diabetes()

#     # # Convert the dataset to a DataFrame
#     # diabetes_df = pd.DataFrame(data=diabetes_sklearn.data,
#     #                         columns=diabetes_sklearn.feature_names)

#     # # Add target variable to the DataFrame
#     # diabetes_df['target'] = diabetes_sklearn.target

#     # print(diabetes_df.head())

#     # # Print the shape of the feature matrix and target vector
#     # print("Shape of Sklearn Diabetes Data:", diabetes_df.shape)
