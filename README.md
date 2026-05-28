# DE-Pipeline-Project
# Spotify Charts ETL & ML Pipeline

An end-to-end data engineering project that streams Spotify chart data, cleans it, runs a machine learning model on it, and visualises the results.

## What It Does

1. **Kafka Producer** — reads from the Spotify Daily Charts dataset and streams it as events
2. **Python Consumer** — consumes the stream, cleans the data, and engineers features
3. **ML Model** — predicts a track's chart rank 7 days ahead using XGBoost
4. **PostgreSQL** — stores raw events, features, and predictions
5. **Power BI** — dashboard connected to PostgreSQL for visualisation

## Stack

- Apache Kafka
- Python (pandas, kafka-python, XGBoost, MLflow)
- PostgreSQL
- Power BI

## Setup

```bash
# Start Kafka and PostgreSQL
docker-compose up -d

# Install dependencies
pip install -r requirements.txt

# Run the consumer
python consumer/consumer.py

# Run the producer
python kafka/producer.py

# Train the model
python ml/train.py
```

## Dataset

[Spotify Daily Charts](https://huggingface.co/datasets/byarbasi/spotify-charts) — daily top 200 and viral 50 charts across multiple regions.
