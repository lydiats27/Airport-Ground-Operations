# ✈️ Airport Ground Operations Analytics

### An End-to-End Data Engineering & Analytics Project

\<p align="center">
&#x20; \<a href="[https://github.com/lydiats27/Airport-Ground-Operations](https://github.com/lydiats27/Airport-Ground-Operations)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-View_Repository-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-View_Repository-181717?style=for-the-badge\&logo=github)" alt="View Repository"/>
&#x20; \</a>
&#x20; \<a href="[https://github.com/lydiats27/Airport-Ground-Operations/tree/main/artifacts](https://github.com/lydiats27/Airport-Ground-Operations/tree/main/artifacts)">
&#x20;   \<img src="[https://img.shields.io/badge/Explore-Analytical_Data-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white](https://img.shields.io/badge/Explore-Analytical_Data-217346?style=for-the-badge\&logo=microsoftexcel\&logoColor=white)" alt="Explore Data"/>
&#x20; \</a>
&#x20; \<a href="#-power-bi-dashboard">
&#x20;   \<img src="[https://img.shields.io/badge/View-Power_BI_Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black](https://img.shields.io/badge/View-Power_BI_Dashboard-F2C811?style=for-the-badge\&logo=powerbi\&logoColor=black)" alt="View Dashboard"/>
&#x20; \</a>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=flat-square\&logo=python\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Apache_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white](https://img.shields.io/badge/Apache_Kafka-231F20?style=flat-square\&logo=apachekafka\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white](https://img.shields.io/badge/Docker-2496ED?style=flat-square\&logo=docker\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/AWS_S3-569A31?style=flat-square&logo=amazons3&logoColor=white](https://img.shields.io/badge/AWS_S3-569A31?style=flat-square\&logo=amazons3\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white](https://img.shields.io/badge/PySpark-E25A1C?style=flat-square\&logo=apachespark\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square\&logo=powerbi\&logoColor=black)"/>
\</p>

---

## 📌 About the Project

Airport ground operations involve multiple interconnected activities, including aircraft arrivals, baggage handling, ground servicing, passenger boarding, and aircraft turnaround.

This project simulates airport ground operations and develops a data pipeline to collect, stream, store, process, and analyze operational events.

The goal is to transform simulated operational data into meaningful insights about airport performance, resource allocation, and flight delays.

### 🎯 Key Objectives

- ✈️ Analyze flight delays and turnaround durations.
- 🔄 Monitor ground operation activities.
- 👷 Examine staff allocation across airport stands.
- 🧳 Analyze baggage cart allocation.
- 📊 Evaluate operational performance using analytical dashboards.

---

## 📑 Table of Contents

- [Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Data Pipeline](#-data-pipeline)
- [Power BI Dashboard](#-power-bi-dashboard)
- [Analytical Outputs](#-analytical-outputs)
- [Repository Structure](#-repository-structure)
- [Getting Started](#-getting-started)
- [Implementation Notes](#-implementation-notes)
- [Project Outcomes](#-project-outcomes)

---

## 🏗️ System Architecture

The project follows a pipeline architecture:

**Generate → Stream → Store → Synchronize → Process → Visualize**

```mermaid
flowchart TD
    A["🐍 Python Event Generator"] --> B["Kafka Producer"]
    B --> C["Apache Kafka<br/>airport_events"]
    C --> D["Kafka Consumer"]
    D --> E[("Amazon S3<br/>Raw JSON Events")]
    E --> F["S3 Synchronization"]
    F --> G["Local JSON Data"]
    G --> H["PySpark Batch Processing"]
    H --> I["Operation Summary"]
    H --> J["Stand Summary"]
    H --> K["Flight Summary"]
    I --> L["Power BI Dashboard"]
    J --> L
    K --> L
```

---

## ⚙️ Technology Stack

| Technology   | Role in the Project                     |
| :----------- | :-------------------------------------- |
| 🐍 Python    | Event generation and pipeline scripting |
| Apache Kafka | Event streaming and message management  |
| Docker       | Kafka containerization                  |
| Amazon EC2   | Cloud computing environment             |
| Amazon S3    | Raw event storage                       |
| PySpark      | Batch processing and data aggregation   |
| Power BI     | Interactive data visualization          |

---

## 🔄 Data Pipeline

### 01. Event Generation 🐍

Python generates simulated airport ground operation events at regular intervals.

Each event contains:

- Event ID and timestamp
- Flight ID and stand ID
- Operation type
- Duration in minutes
- Staff count
- Baggage cart allocation
- Delay in minutes

### 02. Event Streaming 📡

Apache Kafka is used to publish and manage operational events through a Kafka topic named `airport_events`.

Kafka was deployed using Docker.

### 03. Cloud Storage ☁️

A Kafka consumer receives incoming events and stores them as individual JSON objects in Amazon S3.

**S3 storage prefix:**

`raw/streamed_events/`

### 04. Data Synchronization 🔁

A Python synchronization script incrementally downloads new S3 objects into the local analytics environment.

Previously downloaded files are skipped to avoid unnecessary transfers.

### 05. Batch Processing with PySpark ⚡

PySpark processes the collected JSON events and generates three analytical datasets.

\<details>
\<summary>\<b>📊 Operation-Level Analysis\</b>\</summary>

- Total events by operation type
- Average operation duration
- Average delay

\</details>

\<details>
\<summary>\<b>🛫 Stand-Level Analysis\</b>\</summary>

- Total operations by stand
- Staff allocation
- Baggage cart allocation

\</details>

\<details>
\<summary>\<b>✈️ Flight-Level Analysis\</b>\</summary>

- Total events by flight
- Average flight delay
- Maximum recorded delay
- Average operation duration

\</details>

### 06. Data Visualization 📈

The aggregated CSV datasets were imported into Power BI to create an interactive, single-page dashboard.

---

## 📊 Power BI Dashboard

### Airport Operations Overview

The dashboard provides a consolidated view of airport ground operations.



### Dashboard Highlights

| Visual                       | Purpose                           |
| :--------------------------- | :-------------------------------- |
| Total Operations             | Overall operational activity      |
| Average Staff per Operation  | Staff allocation analysis         |
| Average Delay                | Flight delay monitoring           |
| Flights Monitored            | Number of flights analyzed        |
| Average Carts per Operation  | Resource utilization              |
| Average Turnaround           | Operational duration              |
| Operations by Type           | Distribution of ground activities |
| Baggage Handling by Stand    | Stand-level baggage activity      |
| Event Distribution by Flight | Flight-level event comparison     |
| Average Delay by Flight      | Comparative delay analysis        |
| Staff Allocation by Stand    | Resource allocation comparison    |

---

## 📁 Analytical Outputs

The PySpark processing stage generates three analytical CSV datasets.

| Dataset                    | Description                             |
| :------------------------- | :-------------------------------------- |
| `s3_operation_summary.csv` | Operation-level performance metrics     |
| `s3_stand_summary.csv`     | Stand-level resource allocation         |
| `s3_flight_summary.csv`    | Flight-level delay and duration metrics |

📂 [**Explore the analytical datasets**](artifacts/)

---

## 📂 Repository Structure

```text
Airport-Ground-Operations/
│
├── artifacts/
│   ├── s3_flight_summary.csv
│   ├── s3_operation_summary.csv
│   └── s3_stand_summary.csv
│
├── images/
│   └── dashboard_overview.png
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

---

## 🚀 Getting Started

### Prerequisites

- Python
- Docker
- Apache Kafka
- AWS account with appropriate S3 permissions
- Apache Spark / PySpark
- Power BI Desktop

### General Execution Workflow

1. Configure the Kafka environment.
2. Generate simulated airport ground operation events.
3. Publish events to the Kafka topic.
4. Store incoming events in Amazon S3.
5. Synchronize S3 data to the local environment.
6. Execute the PySpark analytics script.
7. Import the generated CSV datasets into Power BI.

> **Note:** AWS credentials and environment-specific configurations must be supplied separately. Never upload AWS access keys, secret keys, or other credentials to GitHub.

---

## 📝 Implementation Notes

- Kafka was used for event streaming and ingestion.
- Amazon S3 served as the raw event storage layer.
- PySpark performed the final analytical processing in batch mode.
- Power BI visualized the aggregated analytical datasets.
- The final dashboard uses batch-processed data, not a live Kafka streaming connection.

**Repository scope:** This repository contains the available Python implementation, analytical CSV outputs, and dashboard screenshot. Some original infrastructure, ingestion-consumer, and Power BI report files are not included in the current repository.

---

## 🏆 Project Outcomes

- Developed a simulated airport ground operations event pipeline.
- Implemented Kafka-based event ingestion.
- Used Amazon S3 for cloud-based raw data storage.
- Applied PySpark for batch analytics.
- Generated flight-level, stand-level, and operation-level analytical datasets.
- Developed an interactive Power BI dashboard for airport operations analysis.

---

\<p align="center">   \<b>✈️ Airport Ground Operations Analytics\</b>   \<br/>   \<i>Collect. Stream. Store. Process. Analyze. Visualize.\</i>   \<br/>\<br/>   \<a href="#-airport-ground-operations-analytics">⬆️ Back to Top\</a> \</p>
