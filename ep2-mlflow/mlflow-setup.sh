#!/bin/bash

POSTGRESQL_PASSWORD=""

helm upgrade -i mlflow community-charts/mlflow \
-n mlflow --create-namespace \
--set backendStore.databaseMigration=true \
--set postgresql.enable=true \
--set postgresql.auth.password=$1 \
--set postgresql.auth.username=mlflow \
--set postgresql.auth.database=mlflow \
--set artifactRoot.proxiedArtifactStorage=true \
--set artifactRoot.defaultArtifactRoot="mlflow-artifacts:/mlartifact" \
--set extraEnvVars.MLFLOW_SERVER_ALLOWED_HOSTS="*" \
--set extraArgs.artifacts-destination="/tmp/mlartifacts" \
--set extraFlags[0]=serveArtifacts

kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=mlflow -n mlflow --timeout=30s
kubectl port-forward svc/mlflow -n mlflow 8081:80 &
echo "MLFLOW is ready at localhost:8081"