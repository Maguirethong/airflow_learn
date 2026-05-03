from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

defauld_args = {
    "owner" : "thong",
    "retries" : 5,
    "retry_delay" : timedelta(minutes=5)
}

def say_hello(ti):
    data = ti.xcom_pull(task_ids = "task1")
    print(f"Hello, I am {data['name']}, {data['age']} years old")
def push_arg(name, age):
    return {
        "name" : name,
        "age" : age
    }

with DAG(
    default_args= defauld_args,
    dag_id= "second_dag_v1",
    description="This is my second DAG",
    start_date= datetime(2026,5,2,2),
    schedule= "@daily"
) as dag:
    task1 = PythonOperator(
        task_id =  "task1",
        python_callable= push_arg,
        op_kwargs= {"name" : "thong", "age" : 19}
    )

    task2 = PythonOperator(
        task_id = "task2",
        python_callable= say_hello
    )

    task1 >> task2

