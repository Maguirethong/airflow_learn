from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

default_args = {
    "owner" : "thong",
    "retries" :  5,
    "retry_delay" : timedelta(minutes=5)
}

with DAG(
    dag_id= "db_connect_airflow",
    description="Connect postgresSQL",
    default_args= default_args,
    start_date=datetime(2026, 4, 15),
    schedule='@daily'
) as dag:
    task1 = SQLExecuteQueryOperator(
    task_id="create_postgre_table",   # không nên có dấu cách
    conn_id="postgre_localhost",     # đổi từ postgres_conn_id → conn_id
    sql="""
        CREATE TABLE IF NOT EXISTS thong_run (
            dt DATE,
            name VARCHAR(10)
        );
    """
    )
    task2 = SQLExecuteQueryOperator(
        task_id = "insert_in_table",
        conn_id = "postgre_localhost",
        sql = '''
            insert into thong_run
        '''
    )
    task1