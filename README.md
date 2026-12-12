# ✈️ Airport Ground Operations Analytics

### An End-to-End Data Engineering & Analytics Project

<p align="center">
  <a href="https://github.com/lydiats27/Airport-Ground-Operations">
    <img src="https://img.shields.io/badge/GitHub-View_Repository-181717?style=for-the-badge&logo=github" alt="View Repository"/>
  </a>
  <a href="https://github.com/lydiats27/Airport-Ground-Operations/tree/main/artifacts">
    <img src="https://img.shields.io/badge/Explore-Analytical_Data-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white" alt="Explore Data"/>
  </a>
  <a href="#-power-bi-dashboard">
    <img src="https://img.shields.io/badge/View-Power_BI_Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="View Dashboard"/>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Apache_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/AWS_S3-569A31?style=flat-square&logo=amazons3&logoColor=white"/>
  <img src="https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white"/>
  <img src="https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black"/>
</p>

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

| Technology | Role in the Project |
|:---|:---|
| 🐍 Python | Event generation and pipeline scripting |
| Apache Kafka | Event streaming and message management |
| Docker | Kafka container
