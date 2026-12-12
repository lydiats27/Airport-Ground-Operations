from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count, sum

spark = SparkSession.builder \
    .appName("AirportGroundOperationsAnalytics") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

data = [
    ("AI101", "A01", "aircraft_arrival", 8, 12),
    ("SG404", "B02", "baggage_handling", 6, 25),
    ("UK303", "C03", "ground_servicing", 5, 18),
    ("6E202", "A02", "turnaround_complete", 7, 35),
    ("AI101", "A01", "baggage_handling", 4, 30),
    ("SG404", "B02", "ground_servicing", 6, 22),
    ("UK303", "C03", "baggage_handling", 5, 40),
    ("6E202", "A02", "ground_servicing", 8, 15)
]

columns = [
    "flight_id", "stand_id", "operation",
    "staff_count", "duration_minutes"
]

df = spark.createDataFrame(data, columns)

# 1. Operation Summary
operation_summary = df.groupBy("operation").agg(
    count("*").alias("total_events"),
    avg("duration_minutes").alias("average_duration")
)

operation_summary.show()

# 2. Stand Utilization
stand_summary = df.groupBy("stand_id").agg(
    sum("staff_count").alias("total_staff_allocated"),
    count("*").alias("operations")
)

stand_summary.show()

# 3. Flight Summary
flight_summary = df.groupBy("flight_id").agg(
    count("*").alias("total_operations"),
    avg("duration_minutes").alias("average_duration"),
    sum("staff_count").alias("total_staff")
)

flight_summary.show()

import csv
import os

os.makedirs("artifacts", exist_ok=True)

def save_csv(dataframe, filename):
    rows = dataframe.collect()

    with open(f"artifacts/{filename}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(dataframe.columns)

        for row in rows:
            writer.writerow(row)

save_csv(operation_summary, "operation_summary")
save_csv(stand_summary, "stand_summary")
save_csv(flight_summary, "flight_summary")

print("SUCCESS: CSV files exported!")

print("SUCCESS: All analytics exported for Power BI!")

spark.stop()

