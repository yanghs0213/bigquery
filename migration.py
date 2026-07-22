# MySQL sakila -> BigQuery k-move0.sakila migration
import pandas as pd
import pandas_gbq
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://root:class1234@localhost/sakila"
)

tables = [
    "actor",
    "address",
    "category",
    "city",
    "country",
    "customer",
    "film",
    "film_actor",
    "film_category",
    "film_text",
    "inventory",
    "language",
    "payment",
    "rental",
    "staff",
    "store"
]

for table in tables:

    print(f"{table} 업로드 중...")

    df = pd.read_sql(f"SELECT * FROM {table}", engine)

    # 구글 BigQuery에 업로드하는 API
    pandas_gbq.to_gbq(
        dataframe=df,
        destination_table=f"sakila.{table}",
        project_id="k-move0",
        if_exists="replace"
    )

print("모든 테이블 업로드 완료")