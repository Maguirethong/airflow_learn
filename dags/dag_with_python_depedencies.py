from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.common.sql.operators.sql import  SQLExecuteQueryOperator
from airflow.operators.python import PythonOperator

default_args = {
    "owner" : "thong",
    "retries" : 5,
    "retry_delay" : timedelta(minutes=2)
}

def get_sklearn():
    import sklearn
    print(sklearn.__version__)

with DAG(
    dag_id="DAG_python_dependencies",
    description="...",
    default_args= default_args,
    start_date= datetime(2026,4,15),
    schedule="@daily"
) as dag:
    task1 = PythonOperator(
        task_id = "task1"
        , python_callable= get_sklearn
    )

    task1