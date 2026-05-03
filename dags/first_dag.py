from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.python import PythonOperator
default_args = {
    "owner" : "thong",
    "retries" : 5,
    "retry_delay" : timedelta(minutes=2)
}

def say_hello(count):
    print(f"Hello world by python task {count}")



with DAG (
    dag_id= "my_first_dag_v2",
    default_args= default_args,
    description= "first dag me write",
    start_date= datetime(2021,7,29,2),
    schedule='@daily'
) as dag:
    task1 = PythonOperator(
        task_id = "first_task",
        python_callable= say_hello,
        op_args=["one"]
    )

    task2 = PythonOperator(
        task_id = "second_task",
        python_callable= say_hello,
        op_args=["second"]   
    )
    
    task1.set_downstream(task2)