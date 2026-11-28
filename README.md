# Retail Big Data Analytics and Demand Forecasting Using Hadoop and Apache Spark

An End-to-End Big Data Analytics, Processing Performance Benchmarking, and Demand Forecasting System Using the UCI Online Retail Dataset.

---

## 1. Project Overview

The **Retail Big Data Analytics and Demand Forecasting** project is an end-to-end data analytics solution designed to process, analyze, and forecast retail transaction data using distributed and non-distributed data processing technologies.

The project uses the **UCI Online Retail Dataset**, which contains 541,909 transaction records collected between December 2010 and December 2011.

The primary objective is to investigate how different data processing frameworks handle retail transaction data, compare their processing performance, extract meaningful business insights, and develop demand and revenue forecasting models.

The system integrates three data processing approaches:

- **Pandas:** Single-machine data processing and aggregation.
- **Apache Spark:** Distributed data processing using Spark DataFrames.
- **Hadoop MapReduce:** Batch-oriented data processing using the Hadoop Streaming framework.

In addition to processing and benchmarking, the project implements forecasting models to estimate future retail revenue and evaluates their performance using standard statistical metrics.

A Streamlit-based interactive dashboard provides a unified interface for exploring retail analytics, forecasting results, and processing performance comparisons.

The complete workflow is:

**Data Acquisition → Data Cleaning → Data Aggregation → Processing Framework Comparison → Demand Forecasting → Performance Evaluation → Interactive Visualization**

---

## 2. Problem Statement

Retail businesses generate large volumes of transactional data through customer purchases, product sales, invoices, and other commercial activities.

Analyzing these transactions efficiently is important for understanding business performance, identifying sales trends, forecasting future revenue, and supporting data-driven decision-making.

However, processing large transaction datasets using traditional single-machine approaches can become computationally expensive as data volume increases.

Furthermore, retail businesses require reliable forecasting techniques to understand future sales patterns and plan their operations.

The project addresses the following challenges:

1. Processing and analyzing large-scale retail transaction data.
2. Comparing traditional data processing with distributed processing frameworks.
3. Identifying meaningful revenue and sales trends from historical transactions.
4. Developing forecasting models for future revenue estimation.
5. Evaluating the accuracy and computational performance of different approaches.
6. Presenting analytical findings through an interactive visualization platform.

---

## 3. Project Objectives

The major objectives are:

1. **Data Acquisition:** Obtain and prepare the UCI Online Retail dataset for analysis.

2. **Data Preprocessing:** Clean transaction records by removing duplicates, cancelled invoices, invalid quantities, invalid prices, and non-product records.

3. **Retail Analytics:** Calculate revenue, sales trends, invoice statistics, product performance, and geographical sales distributions.

4. **Big Data Processing:** Implement transaction aggregation using Pandas, Apache Spark, and Hadoop MapReduce.

5. **Performance Benchmarking:** Compare the processing time and output consistency of the three processing approaches using different dataset scales.

6. **Demand Forecasting:** Implement multiple forecasting models to estimate future weekly retail revenue.

7. **Model Evaluation:** Evaluate forecasting performance using MAE, RMSE, MAPE, and other relevant statistical measures.

8. **Interactive Dashboard:** Develop a Streamlit dashboard for exploring analytics, forecasting results, and processing comparisons.

9. **Reproducibility:** Provide an organized implementation, configuration requirements, and execution instructions.

---

## 4. Dataset Description

### UCI Online Retail Dataset

The project uses the Online Retail dataset provided by the UCI Machine Learning Repository.

**Dataset characteristics:**

| Attribute | Description |
|---|---|
| Dataset Name | Online Retail |
| Source | UCI Machine Learning Repository |
| Total Records | 541,909 |
| Time Period | December 2010 – December 2011 |
| Domain | Retail and E-commerce |
| Data Type | Transactional data |
| Format | Excel / CSV |
| Target Analytical Variable | Revenue |

### Dataset Attributes

The original dataset contains the following important attributes:

| Attribute | Description |
|---|---|
| InvoiceNo | Unique invoice identifier |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Number of products purchased |
| InvoiceDate | Date and time of transaction |
| UnitPrice | Price per unit |
| CustomerID | Customer identification number |
| Country | Customer's country |

### Data Source

UCI Machine Learning Repository:

https://archive.ics.uci.edu/dataset/352/online+retail

The dataset can be downloaded manually or obtained through the project's data acquisition script.

---

## 5. System Architecture and Workflow

The proposed system follows a modular processing architecture consisting of data acquisition, preprocessing, parallel analytical processing, forecasting, benchmarking, and visualization components.

### 5.1 Overall Workflow

```text
             UCI ONLINE RETAIL DATASET
                       |
                       v
                DATA ACQUISITION
                   get_data.py
                       |
                       v
                 DATA CLEANING
                    clean.py
                       |
                       v
              CLEANED TRANSACTION DATA
                       |
          +------------+------------+
          |            |            |
          v            v            v
       PANDAS         SPARK       HADOOP
      PROCESSING    PROCESSING   MAPREDUCE
          |            |            |
          +------------+------------+
                       |
                       v
              AGGREGATED RESULTS
                       |
             +---------+---------+
             |                   |
             v                   v
       PERFORMANCE           REVENUE
       BENCHMARKING         FORECASTING
             |                   |
             v                   v
       PROCESSING TIME      MODEL EVALUATION
       COMPARISON           MAE/RMSE/MAPE
             |                   |
             +---------+---------+
                       |
                       v
              STREAMLIT DASHBOARD
                       |
                       v
             INTERACTIVE ANALYTICS
```

### 5.2 Data Acquisition

The data acquisition module retrieves the original retail dataset from the UCI repository.

Responsibilities include:

- Downloading the original dataset.
- Reading Excel transaction data.
- Converting the dataset into CSV format.
- Preparing the input files for subsequent processing stages.

Implementation: `src/get_data.py`

### 5.3 Data Cleaning and Preprocessing

Raw retail transaction data may contain duplicate entries, cancelled transactions, invalid quantities, and non-product records.

The cleaning module prepares a consistent dataset for analytical processing.

Implementation: `src/clean.py`

The cleaned dataset is used as the common input for the processing frameworks.

### 5.4 Parallel Data Processing

After preprocessing, the cleaned dataset is processed using three different approaches.

**Pandas Processing**

Pandas provides the single-machine processing baseline.

It is used to:

- Perform transaction aggregation.
- Calculate revenue statistics.
- Group records by relevant dimensions.
- Generate reference results for validating the other processing approaches.

Implementation: `src/python_baseline.py`

**Apache Spark Processing**

Apache Spark provides a distributed data processing approach through its DataFrame API.

It is used to:

- Read cleaned transaction data.
- Perform grouped aggregations.
- Calculate retail analytics.
- Measure processing execution time.
- Compare its output with the Pandas baseline.

Implementation: `src/spark_analysis.py`

**Hadoop MapReduce Processing**

Hadoop MapReduce implements the mapper and reducer programming model for batch-oriented data processing.

The implementation uses Hadoop Streaming with Python mapper and reducer scripts.

The mapper processes transaction records and emits intermediate key-value pairs. The reducer combines these intermediate values to generate aggregated results.

Components:

- `src/mapreduce/mapper.py`
- `src/mapreduce/reducer.py`
- `src/mapreduce_runner.py`

The project supports local simulated streaming execution and execution through an actual Hadoop environment.

These execution modes must be distinguished when reporting experimental results.

---

## 6. Data Cleaning Methodology

The following preprocessing rules are applied to the original dataset.

### 6.1 Duplicate Removal

Exact duplicate transaction records are removed to prevent repeated entries from affecting analytical results.

### 6.2 Cancelled Invoice Removal

Invoices beginning with the character `C` are identified as cancelled transactions and excluded.

### 6.3 Invalid Quantity Removal

Records with Quantity less than or equal to zero are removed.

### 6.4 Invalid Unit Price Removal

Records with UnitPrice less than or equal to zero are excluded.

### 6.5 Non-Product Record Removal

Non-product stock codes and service-related records, such as POST, M, DOT, and BANK CHARGES, are excluded from product sales analysis.

### 6.6 Missing Customer Identification

Records with missing CustomerID values are retained because customer identification is not required for calculating product, country, or time-based revenue.

### 6.7 Revenue Calculation

Revenue is calculated at the transaction-line level using:

**Revenue = Quantity × UnitPrice**

This represents gross line-item sales before any additional business adjustments.

The cleaning process generates a cleaned transaction dataset and a cleaning log containing information about the preprocessing operations.

---

## 7. Retail Analytics and Business Insights

The analytics component extracts meaningful information from the cleaned transaction records.

The major analytical dimensions include:

### 7.1 Revenue Analysis

Revenue is calculated from transaction quantities and unit prices.

The analysis helps understand:

- Overall revenue generation.
- Revenue distribution across different periods.
- Sales performance over time.
- Changes in retail business activity.

### 7.2 Weekly Revenue Analysis

Transactions are aggregated into weekly revenue observations.

Weekly aggregation provides a time-series representation of retail performance and serves as the input for forecasting models.

### 7.3 Country-Wise Sales Analysis

Revenue is grouped by country to identify geographical sales distributions and important retail markets.

### 7.4 Product-Level Analysis

Product-related transaction information is analyzed to understand sales contribution and product performance.

### 7.5 Transaction-Level Statistics

Additional analytical information includes invoice counts, customer counts, transaction quantities, and other relevant business statistics.

---

## 8. Demand and Revenue Forecasting

The project implements time-series forecasting models to estimate future weekly retail revenue using historical observations.

The forecasting module operates on the aggregated weekly revenue dataset.

Implementation: `src/forecast.py`

### 8.1 Forecasting Models

The following forecasting approaches are included:

**1. Naive Forecasting**

Uses the most recent observed revenue value as the forecast for the next period.

It acts as a simple baseline for evaluating more advanced forecasting approaches.

**2. Moving Average**

Calculates the average revenue over a fixed historical window.

The project uses a four-week moving average to smooth short-term fluctuations.

**3. Random Forest**

Uses an ensemble of decision trees to model relationships between historical observations and future revenue.

It provides a machine-learning-based forecasting approach for comparison with statistical baselines.

### 8.2 Training and Testing Strategy

The forecasting process uses a chronological, time-based data split.

Historical observations are used for training, while subsequent observations are reserved for testing.

This approach avoids randomly mixing future observations into the training data.

### 8.3 Evaluation Metrics

The forecasting models are evaluated using the following metrics:

**Mean Absolute Error (MAE)**

Measures the average absolute difference between actual and predicted revenue.

**Root Mean Squared Error (RMSE)**

Measures the square root of the average squared prediction error, giving greater weight to larger errors.

**Mean Absolute Percentage Error (MAPE)**

Measures prediction error as a percentage of actual values. It requires special care when actual values are zero or close to zero.

The evaluation results help compare forecasting approaches and identify their relative performance.

---

## 9. Big Data Performance Benchmarking

A major component of the project is comparing the execution performance of different data processing frameworks.

Implementation: `src/benchmark.py`

### 9.1 Processing Frameworks

The benchmark evaluates:

1. Pandas – Single-machine processing.
2. Apache Spark – DataFrame-based processing.
3. Hadoop MapReduce – Mapper and reducer-based processing.

### 9.2 Dataset Scaling

The benchmark supports multiple dataset scales:

- 1x – Original dataset.
- 5x – Five replicated copies.
- 10x – Ten replicated copies.
- 20x – Twenty replicated copies.

The scaling mechanism creates larger datasets by replicating the original records.

These experiments measure processing behavior under increased data volume. They do not represent additional independent retail transactions.

### 9.3 Execution Time Measurement

Each processing framework is executed against the selected dataset scale.

Execution time is measured to evaluate the computational cost of processing the transaction records.

The benchmark also supports repeated executions to reduce the influence of individual timing variations.

### 9.4 Output Consistency

In addition to execution time, the benchmark checks whether the processing frameworks produce matching aggregation results.

Pandas serves as the reference implementation for validating the outputs of Spark and MapReduce.

### 9.5 Benchmark Execution Modes

The Hadoop component supports two modes:

- Local simulated streaming execution.
- Actual Hadoop Streaming execution in a configured Hadoop environment.

Only results generated using the actual Hadoop execution mode should be reported as real Hadoop cluster or Hadoop Streaming execution.

---

## 10. Interactive Streamlit Dashboard

The project includes an interactive dashboard developed using Streamlit.

Implementation: `app/dashboard.py`

The dashboard provides a graphical interface for exploring analytical outputs without requiring users to execute individual processing scripts manually.

Its intended analytical scope includes:

- Retail revenue analysis.
- Weekly sales trends.
- Geographical sales distributions.
- Forecasting results.
- Model performance comparisons.
- Processing framework benchmarking.

The dashboard uses generated project outputs to present analytical information through visualizations and interactive components.

To launch the dashboard:

```bash
streamlit run app/dashboard.py
```

---

## 11. Project Directory Structure

The project follows a modular directory structure to separate application components, source code, datasets, and analytical outputs.

```text
Retail-Intelligence-Agentic-AI/
│
├── app/
│   └── dashboard.py
│
├── data/
│   ├── online_retail_raw.csv
│   └── generated datasets
│
├── results/
│   ├── cleaning_log.csv
│   ├── benchmark results
│   ├── forecasting results
│   └── analytical outputs
│
├── src/
│   ├── get_data.py
│   ├── clean.py
│   ├── python_baseline.py
│   ├── spark_analysis.py
│   ├── forecast.py
│   ├── benchmark.py
│   ├── mapreduce_runner.py
│   │
│   └── mapreduce/
│       ├── mapper.py
│       └── reducer.py
│
├── requirements.txt
├── run_pipeline.py
├── README.md
└── .gitignore
```

*Note: This represents the intended logical organization. Actual generated files and additional modules may vary according to the project version.*

---

## 12. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning and baseline processing |
| Apache Spark | Distributed data processing |
| PySpark | Python interface for Spark |
| Hadoop | Distributed storage and batch processing environment |
| Hadoop Streaming | Python-based MapReduce implementation |
| Streamlit | Interactive dashboard development |
| Scikit-learn | Machine learning and forecasting |
| NumPy | Numerical computations |
| Matplotlib / Plotly | Data visualization, where used |
| Git | Version control |
| GitHub | Source code hosting and collaboration |

---

## 13. Installation and Environment Setup

### 13.1 Prerequisites

Install the following software before executing the project:

- Python 3.10 or a compatible version supported by the dependencies.
- Java 8, 11, or 17 for the configured PySpark environment.
- Apache Spark dependencies through PySpark.
- Hadoop 3.x for actual Hadoop Streaming execution.
- Git for version control.

The actual compatible versions should be verified against the installed dependencies and Java environment.

### 13.2 Clone the Repository

```bash
git clone https://github.com/yashukd24/Retail-Intelligence-Agentic-AI.git
```

Navigate into the project directory:

```bash
cd Retail-Intelligence-Agentic-AI
```

### 13.3 Create a Virtual Environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

Linux / macOS:

```bash
python -m venv venv
source venv/bin/activate
```

### 13.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 13.5 Verify Java Installation

```bash
java -version
```

Ensure that the installed Java version is compatible with the PySpark version used by the project.

---

## 14. Project Execution Guide

### 14.1 Execute the Complete Pipeline

Run:

```bash
python run_pipeline.py
```

The pipeline downloads the original dataset when required and executes the configured processing, analytics, forecasting, and benchmarking stages.

### 14.2 Download and Prepare the Dataset Manually

If automatic downloading fails, download the Online Retail Excel file from the UCI repository.

Run:

```bash
python src/get_data.py --xlsx "Online Retail.xlsx"
```

Then execute:

```bash
python run_pipeline.py
```

### 14.3 Execute the Benchmark Separately

```bash
python src/benchmark.py
```

### 14.4 Execute the Benchmark Without Spark

```bash
python src/benchmark.py --no-spark
```

### 14.5 Execute with Different Dataset Scales

```bash
python src/benchmark.py --scales 1 5 10 20
```

### 14.6 Repeat Benchmark Experiments

```bash
python src/benchmark.py --repeats 3
```

### 14.7 Run Using Synthetic Sample Data

```bash
python run_pipeline.py --sample
```

Synthetic data is intended only for testing and development.

Results produced using synthetic sample data must not be presented as experimental results from the original UCI dataset.

### 14.8 Launch the Dashboard

```bash
streamlit run app/dashboard.py
```

The Streamlit application will provide a local URL through which the dashboard can be accessed in a web browser.

---

## 15. Running on Actual Hadoop

The project supports execution using a configured Hadoop 3.x environment.

For actual Hadoop execution, a single-node pseudo-distributed Hadoop setup is sufficient for experimentation.

### 15.1 Configure Hadoop

Set the Hadoop installation directory:

```bash
export HADOOP_HOME=/path/to/hadoop
```

Configure the required Hadoop environment and start HDFS and YARN services:

```bash
start-dfs.sh
start-yarn.sh
```

### 15.2 Prepare the HDFS Input Directory

```bash
hdfs dfs -mkdir -p /retail
```

Upload the cleaned dataset:

```bash
hdfs dfs -put data/online_retail_clean.csv /retail/input.csv
```

### 15.3 Execute Hadoop Streaming

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
-files src/mapreduce/mapper.py,src/mapreduce/reducer.py \
-mapper mapper.py \
-reducer reducer.py \
-input /retail/input.csv \
-output /retail/out
```

View the generated results:

```bash
hdfs dfs -cat /retail/out/part-*
```

For Spark execution on a Hadoop cluster, configure the input path to use HDFS and set the Spark master to YARN.

Example HDFS input path:

```text
hdfs://localhost:9000/retail/input.csv
```

Actual execution requires a correctly configured Hadoop and Spark environment.

---

## 16. Experimental Evaluation and Reporting Guidelines

To ensure reproducibility and scientific validity, the following considerations should be followed when reporting experimental findings.

### 16.1 Hardware Configuration

Record the experimental machine specifications, including:

- Processor model.
- Number of CPU cores.
- Available RAM.
- Operating system.
- Python version.
- Java version.
- Apache Spark version.
- Hadoop version, where applicable.

### 16.2 Processing Framework Comparison

Report the actual execution times measured on the experimental machine.

The comparison should clearly distinguish:

- Single-machine Pandas execution.
- Spark execution.
- Local simulated MapReduce execution.
- Actual Hadoop Streaming execution.

### 16.3 Dataset Scaling Limitations

The 5x, 10x, and 20x datasets are created through record replication.

They are useful for examining computational scaling but should not be interpreted as new independent business datasets.

### 16.4 Forecasting Limitations

The original dataset covers approximately one year of retail transactions.

After weekly aggregation, the forecasting process has a relatively limited number of observations.

Consequently, forecasting performance may vary between models, and more complex machine learning models may not necessarily outperform simple statistical baselines.

All reported model metrics should be based on actual experimental outputs.

### 16.5 Reproducibility

The same cleaned input data, configuration, processing environment, and evaluation methodology should be used when comparing frameworks.

Synthetic sample data must be excluded from the final research paper's actual experimental findings.

---

## 17. Key Features

- End-to-end retail data processing pipeline.
- Automated dataset acquisition and conversion.
- Transaction-level data cleaning and preprocessing.
- Revenue and weekly sales analytics.
- Pandas-based single-machine processing.
- Apache Spark DataFrame processing.
- Hadoop Streaming MapReduce implementation.
- Multiple dataset scaling configurations.
- Processing time benchmarking.
- Aggregation output consistency validation.
- Weekly revenue forecasting.
- Statistical and machine learning forecasting approaches.
- Forecast evaluation using standard metrics.
- Interactive Streamlit dashboard.
- Modular and reproducible Python implementation.

---

## 18. Limitations

The project has the following limitations:

1. The original dataset represents a historical retail period and may not capture current retail behavior.
2. Weekly aggregation results in a relatively small number of observations for time-series forecasting.
3. Replicated datasets are used for computational benchmarking and do not introduce new information.
4. Local simulated MapReduce execution does not represent actual distributed Hadoop cluster performance.
5. Performance measurements depend on hardware specifications, software versions, memory availability, and execution configuration.
6. Forecasting accuracy depends on historical data patterns and the selected training and testing periods.

---

## 19. Future Enhancements

Potential improvements include:

- Integration of larger and more recent retail datasets.
- Deployment on multi-node Hadoop and Spark clusters.
- Implementation of additional forecasting models such as ARIMA and Exponential Smoothing.
- Advanced product-level demand prediction.
- Customer segmentation and purchasing behavior analysis.
- Inventory optimization and stock management recommendations.
- Automated model selection and hyperparameter optimization.
- Real-time retail transaction processing.
- Cloud-based deployment of the analytics platform.
- Enhanced dashboard functionality and interactive reporting.

---

## 20. Research and Academic Context

This project demonstrates the application of big data technologies and forecasting techniques to retail transaction analytics.

It provides an experimental comparison of single-machine and distributed data processing approaches while exploring historical revenue trends and future revenue estimation.

The implementation supports the practical study of:

- Big Data Analytics.
- Distributed Data Processing.
- Hadoop MapReduce.
- Apache Spark.
- Time-Series Forecasting.
- Machine Learning.
- Data Visualization.
- Performance Benchmarking.

The methodology and experimental findings should be interpreted according to the actual implementation and execution environment documented in the associated research paper.

---

## 21. References

1. UCI Machine Learning Repository, Online Retail Dataset.  
   https://archive.ics.uci.edu/dataset/352/online+retail

2. Apache Hadoop Documentation.  
   https://hadoop.apache.org/docs/

3. Apache Spark Documentation.  
   https://spark.apache.org/docs/latest/

4. Pandas Documentation.  
   https://pandas.pydata.org/docs/

5. Streamlit Documentation.  
   https://docs.streamlit.io/

6. Scikit-learn Documentation.  
   https://scikit-learn.org/stable/

---

## 22. Repository

**GitHub Repository:**  
https://github.com/yashukd24/Retail-Intelligence-Agentic-AI

The repository contains the project source code, processing implementations, analytical components, forecasting modules, dashboard, configuration files, and supporting documentation.

---

**Project:** Retail Big Data Analytics and Demand Forecasting Using Hadoop and Apache Spark

**Domain:** Big Data Analytics and Machine Learning

**Programming Language:** Python

**Repository:** Retail-Intelligence-Agentic-AI