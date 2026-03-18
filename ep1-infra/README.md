## Kubernetes cluster information

The cluster is created with kind locally

- version: 0.31.0

#### Prerequisite:

- Docker daemon needs to be enabled
- kind command installed

Command to create a cluster based on configuration:

```
$ kind create cluster --name mlops-cluster --config kind-config.yaml
```

To verify cluster information:

```
$ kubectl cluster-info --context kind-mlops-cluster

### Output
Kubernetes control plane is running at https://127.0.0.1:64384
CoreDNS is running at https://127.0.0.1:64384/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy

To further debug and diagnose cluster problems, use 'kubectl cluster-info dump'
```

To verify the node group in the cluster

```
$ kubectl get nodes

### Output
NAME                          STATUS   ROLES           AGE   VERSION
mlops-cluster-control-plane   Ready    control-plane   15m   v1.35.0
mlops-cluster-worker          Ready    <none>          14m   v1.35.0
mlops-cluster-worker2         Ready    <none>          14m   v1.35.0
```
