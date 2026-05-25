from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'vyapar360',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'vyapar360_financeops_pipeline',
    default_args=default_args,
    description='Vyapar360 end-to-end data pipeline orchestration',
    schedule_interval=None,  # Manual trigger by default
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['vyapar360', 'financeops', 'analytics'],
) as dag:

    # 1. Validate Source File
    validate_source_file = BashOperator(
        task_id='validate_source_file',
        bash_command='python src/ingestion/validate_source_file.py',
        cwd='/opt/vyapar360',
    )

    # 2. Create Database Objects
    create_db_objects = BashOperator(
        task_id='create_database_objects',
        bash_command='python src/ingestion/create_database_objects.py',
        cwd='/opt/vyapar360',
    )

    # 3. Load Raw Data
    load_raw_data = BashOperator(
        task_id='load_raw_data',
        bash_command='python src/ingestion/load_raw_data.py',
        cwd='/opt/vyapar360',
    )

    # 4. Validate Raw Load
    validate_raw_load = BashOperator(
        task_id='validate_raw_load',
        bash_command='python src/quality/validate_raw_load.py',
        cwd='/opt/vyapar360',
    )

    # 5. dbt Debug
    dbt_debug = BashOperator(
        task_id='dbt_debug',
        bash_command='dbt debug --profiles-dir . || true',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 6. dbt Run Staging
    dbt_run_staging = BashOperator(
        task_id='dbt_run_staging',
        bash_command='dbt run --select staging --profiles-dir .',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 7. dbt Test Staging
    dbt_test_staging = BashOperator(
        task_id='dbt_test_staging',
        bash_command='dbt test --select staging --profiles-dir .',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 8. Validate Staging
    validate_staging = BashOperator(
        task_id='validate_staging',
        bash_command='python src/quality/validate_staging_model.py',
        cwd='/opt/vyapar360',
    )

    # 9. dbt Run Warehouse
    dbt_run_warehouse = BashOperator(
        task_id='dbt_run_warehouse',
        bash_command='dbt run --select warehouse --profiles-dir .',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 10. dbt Test Warehouse
    dbt_test_warehouse = BashOperator(
        task_id='dbt_test_warehouse',
        bash_command='dbt test --select warehouse --profiles-dir .',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 11. Validate Warehouse
    validate_warehouse = BashOperator(
        task_id='validate_warehouse',
        bash_command='python src/quality/validate_warehouse_model.py',
        cwd='/opt/vyapar360',
    )

    # 12. dbt Run Marts
    dbt_run_marts = BashOperator(
        task_id='dbt_run_marts',
        bash_command='dbt run --select marts --profiles-dir .',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 13. dbt Test Marts
    dbt_test_marts = BashOperator(
        task_id='dbt_test_marts',
        bash_command='dbt test --select marts --profiles-dir .',
        cwd='/opt/vyapar360/dbt/vyapar360_analytics',
    )

    # 14. Validate Marts
    validate_marts = BashOperator(
        task_id='validate_marts',
        bash_command='python src/quality/validate_marts.py',
        cwd='/opt/vyapar360',
    )

    # Set up dependencies
    (
        validate_source_file >>
        create_db_objects >>
        load_raw_data >>
        validate_raw_load >>
        dbt_debug >>
        dbt_run_staging >>
        dbt_test_staging >>
        validate_staging >>
        dbt_run_warehouse >>
        dbt_test_warehouse >>
        validate_warehouse >>
        dbt_run_marts >>
        dbt_test_marts >>
        validate_marts
    )
