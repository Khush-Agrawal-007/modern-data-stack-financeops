# Vyapar360 Airflow Orchestration

This directory contains the Apache Airflow DAGs and configuration to orchestrate the Vyapar360 FinanceOps Analytics pipeline.

## Services Included
- **airflow_postgres**: Dedicated PostgreSQL metadata database for Airflow.
- **airflow-webserver**: Airflow UI.
- **airflow-scheduler**: Scheduler for Airflow tasks.
- **airflow-init**: Initialization service to run migrations and create the default admin user.

## Starting Airflow
Airflow is part of the main `docker-compose.yml`. You can start it using:
```bash
make airflow-up
# or
docker compose up -d airflow-webserver airflow-scheduler
```

## Accessing the UI
- **URL**: [http://localhost:8081](http://localhost:8081)
- **Username**: `admin`
- **Password**: `admin`

## Triggering the DAG
The DAG is named `vyapar360_financeops_pipeline`. It orchestrates the entire process from data ingestion through dbt staging, warehouse, and marts, running validation scripts along the way.

To trigger it manually via CLI:
```bash
make airflow-trigger
# or
docker compose exec airflow-webserver airflow dags trigger vyapar360_financeops_pipeline
```
You can also trigger it from the Airflow UI.

## Troubleshooting
If a task fails, check the logs via the Airflow UI. Common issues might involve database connection failures if the `vyapar360_postgres` container is not fully running, or missing packages if `_PIP_ADDITIONAL_REQUIREMENTS` hasn't finished installing.
