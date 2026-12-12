# ✈️ Airport Ground Operations Analytics

An end-to-end data engineering and analytics project that simulates airport ground operations, streams operational events through Apache Kafka, stores raw data in Amazon S3, processes events using PySpark, and generates analytical datasets for Power BI visualization.

## 📌 Project Overview

Airport ground operations involve several activities, including aircraft arrivals, baggage handling, ground servicing, passenger boarding, and turnaround completion.

This project simulates these activities and builds a data pipeline to collect, process, and analyze operational events.

The objective is to derive insights into:
- Flight delays and turnaround durations.
- Ground operation activity.
- Staff and baggage cart allocation.
- Operational performance across airport stands.


## 📊 Power BI Dashboard Preview

![Airport Ground Operations Dashboard](images/dashboard_overview.png)


## 🏗️ Architecture

```mermaid
flowchart TD
    A[Python Event Generator] --> B[Apache Kafka Producer]
    B --> C[Kafka Topic: airport_events]
    C --> D[Kafka Consumer]
    D --> E[Amazon S3 Raw Storage]
    E --> F[S3 Synchronization]
    F --> G[Local JSON Data]
    G --> H[PySpark Batch Processing]
    H --> I[Operation Summary CSV]
    H --> J[Stand Summary CSV]
    H --> K[Flight Summary CSV]
    I --> L[Power BI Dashboard]
    J --> L
    K --> L
```

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Event generation and pipeline scripts |
| Apache Kafka | Event streaming and message management |
| Docker | Containerization of Kafka |
| Amazon EC2 | Cloud computing environment |
| Amazon S3 | Raw event storage |
| PySpark | Batch data processing and analytics |
| Power BI | Data visualization and reporting |

## 🔄 Data Pipeline

### 1. Event Generation
Python generates simulated airport ground operation events at regular intervals.

Each event contains information such as:
- Event ID and timestamp
- Flight ID and stand ID
- Operation type
- Duration in minutes
- Staff count
- Baggage cart allocation
- Delay in minutes

### 2. Event Streaming
Apache Kafka is used to publish and manage operational events through the `airport_events` topic.

Kafka was deployed using Docker.

### 3. Cloud Storage
A Kafka consumer receives events and stores them as individual JSON objects in Amazon S3.

Raw events are stored under:

`raw/streamed_events/`

### 4. Data Synchronization
A Python synchronization script incrementally downloads new S3 objects into the local analytics environment, avoiding unnecessary downloads of previously synchronized files.

### 5. Batch Processing with PySpark
PySpark processes the collected JSON events and generates three analytical datasets.

**Operation-Level Analysis**
- Total events by operation type
- Average operation duration
- Average delay

**Stand-Level Analysis**
- Total operations by stand
- Staff allocation
- Baggage cart allocation

**Flight-Level Analysis**
- Total events by flight
- Average flight delay
- Maximum recorded delay
- Average operation duration

### 6. Data Visualization

The aggregated CSV datasets were imported into Power BI to create an interactive, single-page dashboard titled **Airport Operations Overview**.

The dashboard includes:
- KPI cards for total operations, average delay, staff allocation and turnaround duration.
- Operations by type.
- Baggage handling by stand.
- Flight event distribution.
- Average delay by flight.
- Staff allocation by stand.
- An interactive flight slicer.
## 📊 Analytical Outputs

The project generates three CSV datasets:

| File | Description |
|---|---|
| `s3_operation_summary.csv` | Operation-level performance metrics |
| `s3_stand_summary.csv` | Stand-level resource allocation |
| `s3_flight_summary.csv` | Flight-level delay and duration metrics |

These outputs are available in the `artifacts/` directory.

## 📁 Repository Structure

```text
airport-ground-operations/
│
├── artifacts/
│   ├── s3_flight_summary.csv
│   ├── s3_operation_summary.csv
│   └── s3_stand_summary.csv
│
├── data/
│   └── (Raw event data excluded)
│
├── airport_analytics.py
├── data_generator.py
├── kafka_producer.py
├── kafka_test.py
├── s3_spark_analytics.py
├── spark_kafka_test.py
├── spark_test.py
├── sync_s3.py
│
├── .gitignore
└── README.md
```

## 🚀 Running the Project

### Prerequisites
- Python
- Docker
- Apache Kafka
- AWS account with appropriate S3 permissions
- Apache Spark / PySpark
- Power BI Desktop

### General Workflow

1. Configure the Kafka environment.
2. Generate simulated airport events.
3. Publish events to the Kafka topic.
4. Store incoming events in Amazon S3.
5. Synchronize S3 data to the local environment.
6. Run the PySpark analytics script.
7. Import the generated CSV files into Power BI.

**Note:** AWS credentials and environment-specific configurations must be supplied separately. Never commit access keys or secrets to the repository.

## 📌 Implementation Notes

- Kafka was used for event streaming and ingestion.
- Amazon S3 served as the raw event storage layer.
- PySpark performed the final analytical processing in batch mode.
- Power BI visualized the aggregated analytical datasets.
- The final dashboard is based on batch-processed data, not a live Kafka streaming connection.

The current repository contains the available Python implementation and analytical CSV outputs. Some original infrastructure, ingestion-consumer, and Power BI report files are not included.

## 🎯 Project Outcomes

- Developed a simulated airport ground operations event pipeline.
- Implemented Kafka-based event ingestion.
- Used Amazon S3 for cloud-based raw data storage.
- Applied PySpark for distributed batch analytics.
- Generated flight-level, stand-level, and operation-level analytical datasets.
- Developed an interactive Power BI dashboard for airport operations analysis.

---

**Built as a Data Engineering & Analytics Project.**
