from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count

spark = SparkSession.builder \
    .appName("AirportGroundOperations") \
    .master("local[*]") \
    .getOrCreate()

data = [
    ("AI101", "A01", "aircraft_arrival", 8),
    ("SG404", "B02", "baggage_handling", 6),
    ("UK303", "C03", "ground_servicing", 5),
    ("6E202", "A02", "turnaround_complete", 7),
    ("AI101", "A01", "baggage_handling", 4),
    ("SG404", "B02", "ground_servicing", 6)
]

columns = ["flight_id", "stand_id", "operation", "staff_count"]

df = spark.createDataFrame(data, columns)

print("Airport Ground Operations Summary")

df.groupBy("operation").agg(
    count("*").alias("total_events"),
    avg("staff_count").alias("average_staff")
).show()

spark.stop()