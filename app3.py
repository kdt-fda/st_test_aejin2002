import streamlit as st
from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData
from faker import Faker
import pandas as pd
from streamlit_autorefresh import st_autorefresh


engine = create_engine('sqlite:///users.db')
metadata=MetaData()

users_table = Table('users',metadata,
                    Column('id',Integer,primary_key=True),
                    Column('name',String),
                    Column('email',String),
                    Column('address',String))

metadata.create_all(engine)

fake=Faker()

def generate_fake_data(n=10):
    with engine.connect() as conn:
        conn.execute(users_table.delete())

        #기존 데이터 삭제
        for _ in range(n):
            conn.execute(users_table.insert().values(
            name=fake.name(),
            email=fake.email(),
            address=fake.address()
        ))
        conn.commit()


#가짜 데이터 생성 버튼
if st.button('Generate Fake Data'):
    generate_fake_data(20)
    st.success('Fake data generated!')

#데이터 조회
@st.cache_data
def load_data():
    with engine.connect() as conn:
        query = "SELECT * FROM users"
        return pd.read_sql(query,conn)
    

data=load_data()
st.dataframe(data)
    
st.autorefresh(interval=3000)
