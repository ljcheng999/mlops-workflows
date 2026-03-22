## MLFlow

#### Installation

```
helm repo add community-charts https://community-charts.github.io/helm-charts
helm repo update
```

#### Installation for MLFlow (Please don't do this in production)

```
bash mlflow-setup.sh <POSTGRESQL_PASSWORD>
```

#### Initialize the uv environment

```
uv init                   # Initialize the Python project with UV
uv sync --python 3.13.12  # Create a default virtual environment
source .venv/bin/activate
```

#### Install Python dependencies

```
uv add mlflow scikit-learn pandas
```

#### Run the application

```
make run
```

#### References

- [MLFlow](https://community-charts.github.io/docs/charts/mlflow/basic-installation)
