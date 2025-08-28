# Data Orchestration Pipeline: Airflow + DBT + Superset

This project demonstrates a modular data orchestration pipeline using **Apache Airflow**, **DBT**, and **Apache Superset**. It showcases how raw CSV data can be ingested, transformed, and visualized in a scalable, reproducible manner.

---

## 🔧 Tech Stack

- **Airflow**: DAG-based orchestration of ETL workflows
- **DBT**: SQL-based transformations and testing
- **Superset**: Interactive dashboards for data exploration

---

## 📁 Project Structure

- `airflow/`: Contains the DAG file (`dag_pipeline.py`) that schedules ingestion and transformation tasks.
- `dbt/`: Includes DBT models, configurations (`dbt_project.yml`, `profiles.yml`), and SQL transformations.
- `superset/`: JSON export of the dashboard created in Superset.
- `requirements.txt`: Lists Python dependencies for local setup.

---

## 🚀 How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/data-orchestration-project.git
   cd data-orchestration-project
