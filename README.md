# Estudo Vitarela

Esse estudo surgiu como uma atividade da cadeira "Banco de Dados: Não Convencionais" 
com o intuito de praticarmos MongoDB e Neo4J; porém, decidimos contextualizá-la 
para os problemas de uma empresa real que lida com o gerenciamento de máquinas 
executando em seu estado ótimo.

Nosso objetivo aqui é construir uma infraestrutura que comporte observabilidade 
dos sensores, mensageria para os dados e seus respectivos fluxos, os bancos de 
dados que vamos usar e um fluxo de ML que age em tempo real para controlar as máquinas 
para o seu estado ideal. 

Logo, é possível imaginar dois fluxos:
1. Sensor -> CLP -> Kafka -> [MongoDB, Neo4j, Clickhouse] -> ML -> CLP -> Atuador
2. Sensor -> CLP -> Zabbix

Para fins desse estudo, não usaremos cloud. Ainda assim, usaremos Kubernetes 
para gerenciamento dessa infraestrutura e MLOps.

O que vamos usar:
- k3s (kubernetes)
- helm (kubernetes package manager)

## Build

Instalando o kubectl e o k3s (kubernetes):

```{bash}
sudo apt update
sudo apt install kubectl

curl -sfL https://get.k3s.io | sh - 

sudo k3s kubectl get node 

```

Configurando permissões para o seu usuário:

```{bash}
mkdir -p ~/.kube

sudo cp /etc/rancher/k3s/k3s.yaml ~/.kube/config

sudo chown "$USER:$USER" ~/.kube/config

chmod 600 ~/.kube/config
```

Instalando o Helm:

```{bash}
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash

helm version
```

Adicionando o Zabbix:

```{bash}
helm repo add zabbix-chart-7.4 https://cdn.zabbix.com/zabbix/integrations/kubernetes-helm/7.4/
helm repo update

helm search repo zabbix-chart-7.4
kubectl create namespace monitoring

helm install zabbix zabbix-chart-7.4/zabbix-helm-chart --namespace monitoring

```

```{bash}
helm repo add zabbix-community https://zabbix-community.github.io/helm-zabbix
helm repo update

kubectl create namespace monitoring

helm install zabbix zabbix-community/helm-zabbix \
  -n monitoring \
  --dependency-update \
  -f values.yaml
```

## Help

```{bash}
k3s kubectl get nodes
sudo systemctl stop k3s
```
