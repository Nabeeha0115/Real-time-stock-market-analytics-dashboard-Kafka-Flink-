from pyflink.datastream import StreamExecutionEnvironment

env = StreamExecutionEnvironment.get_execution_environment()

print("Apache Flink Job Started")

env.execute(
    "Stock Analytics Processing"
)