from kafka import KafkaProducer
import json
import random
import time
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

stocks = {
    "AAPL": 210,
    "GOOG": 180,
    "TSLA": 320,
    "MSFT": 450,
    "AMZN": 195
}

topic_name = "stock-topic"

print("Sending stock data...")

while True:

    symbol = random.choice(list(stocks.keys()))

    price_change = random.uniform(-5,5)

    stocks[symbol] += price_change

    stock_data = {
        "symbol": symbol,
        "price": round(stocks[symbol],2),
        "volume": random.randint(100,5000),
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    producer.send(
        topic_name,
        value=stock_data
    )

    producer.flush()

    print(stock_data)

    time.sleep(1)