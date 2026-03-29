import mlflow, os, logging
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.linear_model import ElasticNet
from dotenv import load_dotenv


def eval_matrice(actual, predict):
    rmse = mean_squared_error(actual, predict) ** 0.5
    mae = mean_absolute_error(actual, predict)
    # r2 = r2_score
    r2 = r2_score(actual, predict)
    return rmse, mae, r2


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARN)
    logger = logging.getLogger(__name__)

    load_dotenv(dotenv_path="conf/.env")

    tracking_uri = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:8081")
    mlflow.set_tracking_uri(tracking_uri)
    print(f"tracking uri", mlflow.get_tracking_uri())
    # mlflow.set_experiment("Diabetes_ElasticNet_v1")

    data_directory_path = "src/mlflow/data"
    data_filename = "diabetes.csv"
    data_full_path = data_directory_path + "/" + data_filename
    if not os.path.exists(data_full_path):
        from utils.load_export_data import load_export_data

        load_export_data(data_directory_path, data_filename, data_full_path)

    try:
        df = pd.read_csv(data_full_path)
    except Exception as e:
        logger.exception("Unable to read the csv file. Error: %s", e)

    X = df.drop("target", axis=1)
    Y = df["target"]

    train_X, test_X, train_Y, test_Y = train_test_split(X, Y)
    alpha = 0.5
    l1_ratio = 0.5

    ######################################################
    # result = mlflow.run(
    #     ".",
    #     parameters={"alpha": alpha, "l1_ratio": l1_ratio},
    #     experiment_name="Diabetes_ElasticNet_v1",
    # )

    ######################################################
    # with mlflow.run(run_name="ljc_diabetes"):
    #     lr = ElasticNet(alpha=alpha, l1_ratio=l1_ratio, random_state=2323)
    #     lr.fit(train_X, train_Y)

    #     # Calculate Loss Function
    #     predict = lr.predict(test_X)

    #     (rmse, mae, r2) = eval_matrice(test_Y, predict)

    #     # mlflow.log_param("alpha", alpha)
    #     # mlflow.log_param("l1_ratio", l1_ratio)
    #     # mlflow.log_param("rmse", rmse)
    #     # mlflow.log_param("mae", mae)
    #     # mlflow.log_param("r2", r2)

    #     mlflow.log_param("alpha", alpha)
    #     mlflow.log_param("l1_ratio", l1_ratio)
    #     mlflow.log_metric("rmse", rmse)
    #     # mlflow.log_metric("r2", r2)
    #     mlflow.log_param("r2", r2)
    #     mlflow.log_metric("mae", mae)

    #     mlflow.sklearn.log_model(
    #         sk_model=lr, artifact_path="model", registered_model_name="DEM"
    #     )
    #     print("Done with Python SDK")

    ######################################

    with mlflow.start_run():
        lr = ElasticNet(alpha=alpha, l1_ratio=l1_ratio, random_state=2323)
        lr.fit(train_X, train_Y)

        # Calculate Loss Function
        predicted_qualities = lr.predict(test_X)

        (rmse, mae, r2) = eval_matrice(test_Y, predicted_qualities)

        ###
        # mlflow.log_param("alpha", alpha)
        mlflow.log_param("l1_ratio", l1_ratio)
        mlflow.log_metric("rmse", rmse)
        mlflow.log_metric("r2", r2)
        mlflow.log_metric("mae", mae)

        ###
        # mlflow.log_param("alpha", alpha)
        # mlflow.log_param("l1_ratio", l1_ratio)
        # mlflow.log_param("rmse", rmse)
        # mlflow.log_param("mae", mae)
        # mlflow.log_param("r2", r2)

        ###
        # mlflow.log_param("alpha", alpha)
        # mlflow.log_param("l1_ratio", l1_ratio)
        # mlflow.log_metric("rmse", rmse)
        # # mlflow.log_metric("r2", r2)
        # mlflow.log_param("r2", r2)
        # mlflow.log_metric("mae", mae)

        ###### predict = lr.predict(train_X)

        mlflow.sklearn.log_model(
            sk_model=lr, artifact_path="model", registered_model_name="DEM"
        )
        print("Done with mlflow CLI")
