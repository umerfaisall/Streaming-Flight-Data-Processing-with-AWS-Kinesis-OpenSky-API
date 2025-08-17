# Real-Time Data Streaming Architecture 🚀

This project implements a **real-time data streaming pipeline** using **AWS services**.  
It fetches data from an external API, streams it in real-time, processes it, and stores it for analytics.

---

## 📌 Architecture Overview

The pipeline consists of the following steps:

1. **Data Producer (AWS Lambda)**  
   - Fetches data from an external API.  
   - Pushes data into a **Kinesis Data Stream**.

2. **Kinesis Data Stream**  
   - Acts as the backbone for real-time data ingestion.  
   - Can be consumed by multiple downstream services.  

3. **Real-Time Analytics (Kinesis Data Analytics)**  
   - Runs SQL-like queries on streaming data.  
   - Helps with monitoring, filtering, and aggregations in real time.  

4. **Data Consumer (AWS Lambda)**  
   - Consumes data from the Kinesis Stream.  
   - Cleans, enriches, or transforms the data.  
   - Stores the processed data in **NoSQL storage (DynamoDB)**.

5. **NoSQL Storage (DynamoDB)**  
   - Stores structured/processed data.  
   - Provides fast queries for applications or dashboards.  

6. **Glue / Spark ETL**  
   - Runs ETL jobs on data stored in DynamoDB.  
   - Prepares data for reporting, analytics, or machine learning workloads.  

---

## 🏗 Architecture Diagram
![alt text](image.png)
### Simplified Pipeline
