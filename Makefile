.PHONY: setup install validate-data profile-data clean docker-up docker-down create-schemas load-raw validate-raw-load phase-2

setup:
	@echo "Setting up the project environment..."
	# TODO: Add setup commands (e.g. virtual environment creation)

install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt

validate-data:
	@echo "Validating raw data..."
	python src/ingestion/validate_source_file.py

profile-data:
	@echo "Running data profiling..."
	# TODO: Run profiling script

clean:
	@echo "Cleaning up..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

docker-up:
	docker compose up -d

docker-down:
	docker compose down

create-schemas:
	python src/ingestion/create_database_objects.py

load-raw:
	python src/ingestion/load_raw_data.py

validate-raw-load:
	python src/quality/validate_raw_load.py

phase-2: docker-up
	timeout 5
	python src/ingestion/create_database_objects.py
	python src/ingestion/load_raw_data.py
	python src/quality/validate_raw_load.py

dbt-debug:
	cd dbt/vyapar360_analytics && dbt debug --profiles-dir .

dbt-run:
	cd dbt/vyapar360_analytics && dbt run --profiles-dir .

dbt-test:
	cd dbt/vyapar360_analytics && dbt test --profiles-dir .

dbt-docs-generate:
	cd dbt/vyapar360_analytics && dbt docs generate --profiles-dir .

validate-staging:
	python src/quality/validate_staging_model.py

phase-3: dbt-debug dbt-run dbt-test dbt-docs-generate validate-staging

dbt-run-warehouse:
	cd dbt/vyapar360_analytics && dbt run --select warehouse --profiles-dir .

dbt-test-warehouse:
	cd dbt/vyapar360_analytics && dbt test --select warehouse --profiles-dir .

validate-warehouse:
	python src/quality/validate_warehouse_model.py

phase-4: dbt-run-warehouse dbt-test-warehouse validate-warehouse

validate-marts:
	python src/quality/validate_marts.py

phase-5:
	cd dbt/vyapar360_analytics && dbt run --select marts --profiles-dir .
	cd dbt/vyapar360_analytics && dbt test --select marts --profiles-dir .
	python src/quality/validate_marts.py

airflow-up:
	docker compose up -d airflow-webserver airflow-scheduler

airflow-down:
	docker compose down

airflow-logs:
	docker compose logs -f airflow-webserver airflow-scheduler

airflow-dag-list:
	docker compose exec airflow-webserver airflow dags list

airflow-trigger:
	docker compose exec airflow-webserver airflow dags trigger vyapar360_financeops_pipeline

phase-6:
	docker compose up -d
	docker compose exec airflow-webserver airflow dags list
