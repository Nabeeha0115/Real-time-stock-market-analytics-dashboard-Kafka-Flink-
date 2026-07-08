import streamlit as st
import pandas as pd
from kafka import KafkaConsumer
import json
import plotly.express as px

st.title("📈 Real-Time Stock Analytics Dashboard")

consumer = KafkaConsumer(
    'stock-topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

data_placeholder = st.empty()

stock_data = []

for message in consumer:
    stock_data.append(message.value)

    if len(stock_data) > 20:
        stock_data.pop(0)

    df = pd.DataFrame(stock_data)

    with data_placeholder.container():

        st.subheader("Live Stock Data")
        st.dataframe(df)

        fig1 = px.line(
            df,
            x='timestamp',
            y='price',
            color='symbol',
            title="Real-Time Price Trend"
        )

        st.plotly_chart(fig1, use_container_width=True)

        fig2 = px.bar(
            df,
            x='symbol',
            y='volume',
            title="Trading Volume"
        )

        st.plotly_chart(fig2, use_container_width=True)