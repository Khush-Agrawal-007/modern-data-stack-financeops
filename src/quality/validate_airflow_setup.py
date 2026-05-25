import sys
import yaml
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.config import REPORTS_DIR
from src.utils.logger import get_logger

logger = get_logger("validate_airflow_setup")
REPORT_FILE = REPORTS_DIR / "phase_6_airflow_orchestration_report.md"

def main():
    logger.info("Validating Airflow orchestration setup...")
    issues = []
    
    # 1. Check docker-compose.yml
    docker_compose_path = PROJECT_ROOT / "docker-compose.yml"
    services = []
    if docker_compose_path.exists():
        with open(docker_compose_path, 'r') as f:
            compose_data = yaml.safe_load(f)
            services = list(compose_data.get('services', {}).keys())
            if 'airflow-webserver' not in services or 'airflow-scheduler' not in services:
                issues.append("Airflow services missing in docker-compose.yml")
    else:
        issues.append("docker-compose.yml not found")

    # 2. Check DAG file exists
    dag_path = PROJECT_ROOT / "airflow" / "dags" / "vyapar360_financeops_pipeline_dag.py"
    if not dag_path.exists():
        issues.append(f"DAG file not found at {dag_path}")
    else:
        # 3. Check DAG ID and tasks exist in file
        with open(dag_path, 'r') as f:
            content = f.read()
            if "'vyapar360_financeops_pipeline'" not in content and '"vyapar360_financeops_pipeline"' not in content:
                issues.append("DAG ID 'vyapar360_financeops_pipeline' not found in DAG file")
            
            required_tasks = [
                'validate_source_file',
                'create_database_objects',
                'load_raw_data',
                'validate_raw_load',
                'dbt_debug',
                'dbt_run_staging',
                'dbt_test_staging',
                'validate_staging',
                'dbt_run_warehouse',
                'dbt_test_warehouse',
                'validate_warehouse',
                'dbt_run_marts',
                'dbt_test_marts',
                'validate_marts'
            ]
            for task in required_tasks:
                if f"task_id='{task}'" not in content and f'task_id="{task}"' not in content:
                    issues.append(f"Task '{task}' not found in DAG file")

    ready = "Yes" if not issues else "No"
    
    report = f"""# Phase 6 Airflow Orchestration Report

## Orchestration Summary
- **DAG Name:** vyapar360_financeops_pipeline
- **DAG File:** `airflow/dags/vyapar360_financeops_pipeline_dag.py`
- **Airflow Services Added:**
  - `airflow-webserver`: UI for monitoring
  - `airflow-scheduler`: Task execution engine
  - `airflow-init`: Database migration and setup
  - `airflow_postgres`: Isolated metadata database

## Task List & Dependency Order
1. `validate_source_file`
2. `create_database_objects`
3. `load_raw_data`
4. `validate_raw_load`
5. `dbt_debug`
6. `dbt_run_staging`
7. `dbt_test_staging`
8. `validate_staging`
9. `dbt_run_warehouse`
10. `dbt_test_warehouse`
11. `validate_warehouse`
12. `dbt_run_marts`
13. `dbt_test_marts`
14. `validate_marts`

## Docker Compose Services Validated
- {', '.join(services)}

## Validation Commands
- **Check DAG list:** `make airflow-dag-list`
- **Trigger DAG:** `make airflow-trigger`
- **Check logs:** `make airflow-logs`

## Issues Found
"""
    if issues:
        for issue in issues:
            report += f"- {issue}\n"
    else:
        report += "- None\n"
        
    report += f"""
## Readiness for Phase 7
- **Ready for Phase 7:** {ready}
"""

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(REPORT_FILE, 'w') as f:
        f.write(report)
        
    if issues:
        logger.error(f"Validation failed with issues: {issues}")
        sys.exit(1)
    else:
        logger.info(f"Validation passed. Report generated at {REPORT_FILE}")

if __name__ == "__main__":
    main()
