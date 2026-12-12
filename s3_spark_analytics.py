import os
import glob
import json

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    count,
    avg,
    sum,
    max,
    round,
    desc
)
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
    BooleanType
)

# =====================================================
# 1. CONFIGURATION
# =====================================================

INPUT_DIR = "data/raw"
OUTPUT_DIR = "artifacts"

# Create output directory if it does not exist
os.makedirs(OUTPUT_DIR, exist_ok=True)


# =====================================================
# 2. INITIALIZE SPARK
# =====================================================

spark = SparkSession.builder \
    .appName("AirportGroundOperations") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")


try:

    # =====================================================
    # 3. READ DOWNLOADED S3 EVENT FILES
    # =====================================================

    json_files = glob.glob(os.path.join(INPUT_DIR, "*.json"))

    print("\n========== DATA INGESTION ==========")
    print("JSON files found:", len(json_files))

    if not json_files:
        raise FileNotFoundError(
            f"No JSON files found in {INPUT_DIR}. "
            "Run sync_s3.py first."
        )

    records = []

    for file_path in json_files:
        with open(file_path, "r", encoding="utf-8") as file:
            records.append(json.load(file))

    # =====================================================
    # 4. DEFINE DATA SCHEMA
    # =====================================================

    schema = StructType([
        StructField("event_id", StringType(), True),
        StructField("timestamp", StringType(), True),
        StructField("flight_id", StringType(), True),
        StructField("stand_id", StringType(), True),
        StructField("operation", StringType(), True),
        StructField("duration_minutes", IntegerType(), True),
        StructField("staff_count", IntegerType(), True),
        StructField("baggage_carts", IntegerType(), True),
        StructField("delay_minutes", IntegerType(), True),
        StructField("simulated", BooleanType(), True),
    ])

    df = spark.createDataFrame(records, schema=schema)

    # =====================================================
    # 5. TOTAL EVENTS
    # =====================================================

    print("\n========== TOTAL EVENTS ==========")

    total_events = df.count()

    print("Total Events:", total_events)

    # =====================================================
    # 6. OPERATION PERFORMANCE
    # =====================================================

    print("\n========== OPERATION PERFORMANCE ==========")

    operation_summary = df.groupBy("operation").agg(
        count("*").alias("total_events"),
        round(avg("duration_minutes"), 2).alias("average_duration"),
        round(avg("delay_minutes"), 2).alias("average_delay")
    )

    operation_summary.show(truncate=False)

    # =====================================================
    # 7. STAND RESOURCE ANALYSIS
    # =====================================================

    print("\n========== STAND RESOURCE ANALYSIS ==========")

    stand_summary = df.groupBy("stand_id").agg(
        sum("staff_count").alias("total_staff_allocated"),
        count("*").alias("total_operations"),
        sum("baggage_carts").alias("total_baggage_carts")
    )

    stand_summary.show(truncate=False)

    # =====================================================
    # 8. FLIGHT DELAY ANALYSIS
    # =====================================================

    print("\n========== FLIGHT DELAY ANALYSIS ==========")

    flight_summary = df.groupBy("flight_id").agg(
        count("*").alias("total_events"),
        round(avg("delay_minutes"), 2).alias("average_delay"),
        max("delay_minutes").alias("maximum_delay"),
        round(avg("duration_minutes"), 2).alias("average_duration")
    ).orderBy(desc("average_delay"))

    flight_summary.show(truncate=False)

    # =====================================================
    # 9. EXPORT CSV FILES FOR POWER BI
    # =====================================================

    print("\n========== EXPORTING POWER BI DATA ==========")

    output_files = {
        "operation": os.path.join(
            OUTPUT_DIR, "s3_operation_summary.csv"
        ),
        "stand": os.path.join(
            OUTPUT_DIR, "s3_stand_summary.csv"
        ),
        "flight": os.path.join(
            OUTPUT_DIR, "s3_flight_summary.csv"
        )
    }

    # Existing files are automatically overwritten
    operation_summary.toPandas().to_csv(
        output_files["operation"],
        index=False
    )

    stand_summary.toPandas().to_csv(
        output_files["stand"],
        index=False
    )

    flight_summary.toPandas().to_csv(
        output_files["flight"],
        index=False
    )

    print("\nSUCCESS: S3 event analytics completed!")

    print("\nUpdated CSV files:")

    for name, path in output_files.items():
        print(f"{name}: {os.path.abspath(path)}")

    print("\nSUCCESS: CSV files exported for Power BI!")

finally:
    spark.stop()