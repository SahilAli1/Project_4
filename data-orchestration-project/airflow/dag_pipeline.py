from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG('data_pipeline', start_date=datetime(2023, 1, 1), schedule_interval='@daily', catchup=False) as dag:
    ingest = BashOperator(task_id='ingest_csv', bash_command='echo "Ingesting CSV..."')
    transform = BashOperator(task_id='run_dbt', bash_command='dbt run')

    ingest >> transform
