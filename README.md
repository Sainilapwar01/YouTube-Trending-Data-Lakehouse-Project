# YouTube Trending Data Lakehouse Project

## 📖 Overview
This project aims to securely manage, streamline, and perform analysis on structured and semi-structured YouTube videos data based on video categories and trending metrics. The goal is to build a scalable, cloud-based solution that ingests data from multiple sources, transforms it for analysis, and provides insights through dashboards.

---

## 🎯 Project Goals

- **Data Ingestion**  
  Build mechanisms to ingest data from various sources, ensuring seamless and automated data collection.

- **ETL System**  
  Transform raw data into structured formats suitable for analytics and reporting.

- **Data Lake**  
  Store data from multiple sources in a centralized repository, enabling easy access and management.

- **Scalability**  
  Design the system to scale as the data volume grows over time.

- **Cloud Integration**  
  Leverage AWS cloud infrastructure to handle large-scale data processing and storage efficiently.

- **Reporting & Insights**  
  Create dashboards that provide answers to business questions using machine learning-powered analytics.

---

## ☁ Services Used

- **Amazon S3**  
  Object storage with scalability, availability, and security for storing raw and processed datasets.

- **AWS IAM**  
  Identity and access management to securely manage permissions for AWS services and resources.

- **Amazon QuickSight**  
  A scalable, serverless business intelligence (BI) service that allows embedding dashboards and insights powered by machine learning.

- **AWS Glue**  
  Serverless data integration service that simplifies the discovery, preparation, and combination of datasets for analytics.

- **AWS Lambda**  
  Serverless compute service that executes code without the need to manage servers, used for data processing and transformation.

- **AWS Athena**  
  Interactive query service that enables querying data directly in S3 without the need for a separate database.

---

## 📂 Dataset Used

This project uses the [YouTube Trending Videos Dataset](https://www.kaggle.com/datasets/datasnaek/youtube-new) from Kaggle.  
The dataset includes:

- Daily trending videos from multiple regions
- Up to 200 trending videos per day
- Video metadata including titles, tags, views, likes, dislikes, comments, and category information
- Data stored in CSV format for various regions with additional JSON files for category mapping

---

## 🏗 Architecture Diagram

![Data Architecture Diagram](./architecture.jpeg)

The architecture follows a data lake approach where data is ingested into S3, processed with AWS Lambda and Glue, cataloged, and queried via Athena. Insights are visualized using QuickSight.

---

## 🚀 How to Run

1. Upload the dataset to Amazon S3.
2. Configure AWS services:
   - Set up IAM roles and permissions
   - Create Glue tables for metadata
   - Configure Lambda functions for processing
3. Run ETL pipelines using Glue and Lambda.
4. Query the data using Athena.
5. Visualize data using QuickSight dashboards.

---

## 📈 Future Enhancements

- Incorporate additional datasets such as user engagement metrics
- Integrate machine learning models to predict trends
- Automate data workflows using AWS Step Functions
- Implement access controls and monitoring for data security

---



