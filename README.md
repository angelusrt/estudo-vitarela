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

Para fins desse estudo, não usaremos cloud nem Kubernetes. 

## Build

```{bash}
docker compose up
```

## Help

Visualizando tabelas no mongodb: 

```{bash}
docker compose exec mongodb mongosh

## show dbs -- inside shell
```
