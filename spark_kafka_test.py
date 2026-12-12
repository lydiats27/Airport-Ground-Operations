from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("AirportKafkaStreaming") \
    .master("local[*]") \
    .config(
        "spark.jars.packages",
        "org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.0"
    ) \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

print("Spark version:", spark.version)
print("Spark-Kafka connector initialized!")

spark.stop()

