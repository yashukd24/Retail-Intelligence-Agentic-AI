# Agentic AI for Retail Intelligence: Multi-Agent Sales Analytics, Demand Forecasting, and Decision Support

**An Integrated Retail Analytics Framework Using Big Data Processing, Time-Series Forecasting, and Proposed Multi-Agent Orchestration**

---

## Abstract

Retail businesses generate substantial volumes of transactional data that can support sales analysis, demand forecasting, and business decision-making. This project presents an integrated retail intelligence framework combining traditional retail analytics, comparative big data processing, revenue forecasting, and a proposed Agentic AI multi-agent architecture.

The system uses the UCI Online Retail dataset, containing 541,909 transaction records collected between December 2010 and December 2011. The analytical pipeline performs transaction preprocessing, revenue calculation, product-wise and country-wise analysis, weekly revenue aggregation, and forecasting.

Seven forecasting models are evaluated: Naive, Four-Week Moving Average, Holt-Winters Exponential Smoothing, ARIMA(1,1,1), Ridge Regression, Random Forest, and Gradient Boosting. An expanding-window rolling-origin evaluation strategy generates 26 one-step-ahead forecasts. Model performance is assessed using MAE, RMSE, MAPE, sMAPE, MASE, and R².

The project also compares Pandas, Apache Spark, and Hadoop MapReduce using equivalent aggregation operations and multiple dataset scales. A Streamlit dashboard integrates the analytical results, forecasting outputs, and processing performance information.

Additionally, the research proposes a LangGraph-based multi-agent architecture consisting of a Supervisor Agent and five specialised agents for sales analysis, forecasting, anomaly detection, business recommendations, and report generation. This agentic extension is proposed for further development and is distinguished from the implemented experimental pipeline.

---

## 1. Introduction and Project Overview

The **Agentic AI for Retail Intelligence: Multi-Agent Sales Analytics, Demand Forecasting, and Decision Support** project focuses on transforming historical retail transaction records into meaningful business information through data analytics, big data processing, forecasting, and intelligent decision-support concepts.

Retail organisations generate transactional information through invoices, product purchases, customer activities, quantities sold, prices, and geographical sales. Analysing these records helps businesses understand their sales performance, identify important markets, recognise revenue patterns, and estimate future demand.

The project develops an integrated analytical pipeline using the UCI Online Retail dataset. It combines three major areas:

1. Retail transaction analytics and business intelligence.
2. Comparative performance evaluation of different data processing frameworks.
3. Statistical and machine learning-based weekly revenue forecasting.

The analytical outputs are presented through an interactive Streamlit dashboard.

The research also proposes extending the existing analytical pipeline through a collaborative multi-agent system using LangGraph. The proposed system coordinates specialised agents to perform different retail intelligence tasks through a central Supervisor Agent.

### 1.1 Core Components

**Retail Analytics**

Examines historical transaction information to understand revenue generation, product performance, geographical sales distribution, invoice activity, and weekly revenue trends.

**Big Data Processing**

Implements equivalent analytical operations using:

- Python Pandas.
- Apache Spark DataFrames.
- Hadoop MapReduce.

**Demand and Revenue Forecasting**

Evaluates seven forecasting approaches using historical weekly revenue observations and chronological validation.

**Interactive Visualization**

Uses Streamlit to present sales analytics, forecasting results, and processing performance comparisons.

**Proposed Agentic AI Architecture**

Introduces a Supervisor Agent and five specialised agents to coordinate analytical tasks and generate integrated decision-support outputs.

### 1.2 Complete Research Workflow

```text
                 UCI ONLINE RETAIL DATASET
                            |
                            v
                    DATA ACQUISITION
                            |
                            v
                 DATA CLEANING AND
                    PREPROCESSING
                            |
                            v
                  CLEANED TRANSACTION DATA
                            |
             +--------------+--------------+
             |              |              |
             v              v              v
          PANDAS          SPARK          HADOOP
         PROCESSING     PROCESSING      MAPREDUCE
             |              |              |
             +--------------+--------------+
                            |
                            v
                  RETAIL DATA AGGREGATION
                            |
               +------------+------------+
               |                         |
               v                         v
       PROCESSING PERFORMANCE      WEEKLY REVENUE
          BENCHMARKING               AGGREGATION
               |                         |
               v                         v
       EXECUTION TIME AND          FORECASTING MODELS
       OUTPUT CONSISTENCY                 |
                                         v
                                  MODEL EVALUATION
                                         |
               +-------------------------+
               |
               v
             STREAMLIT DASHBOARD
               |
               v
       INTERACTIVE RETAIL ANALYTICS

       PROPOSED AGENTIC EXTENSION
               |
               v
          SUPERVISOR AGENT
               |
       +-------+-------+-------+-------+-------+
       |       |       |       |       |
       v       v       v       v       v
     SALES  FORECAST ANOMALY RECOMMENDATION REPORT
    ANALYSIS  AGENT  DETECTION    AGENT     AGENT
     AGENT           AGENT
               |
               v
       INTEGRATED DECISION SUPPORT
```

The upper workflow represents the analytical and experimental pipeline. The lower workflow represents the proposed multi-agent extension described in the research paper.

---

## 2. Problem Statement

Retail businesses generate large quantities of transactional data through daily purchases, product sales, customer interactions, and invoice records.

Although these transactions contain valuable information, extracting useful insights requires appropriate preprocessing, analytical techniques, computational frameworks, and forecasting methodologies.

Traditional analytical approaches may require separate execution of different tasks, making the overall process less integrated. Additionally, different data processing frameworks introduce different computational overheads and execution characteristics.

Retail businesses also require reliable methods for understanding historical revenue behaviour and estimating future sales. Forecasting models must be evaluated carefully because more complex algorithms do not necessarily provide better predictions, particularly when historical observations are limited.

The research addresses the following problems:

1. How can raw retail transaction records be cleaned and transformed into reliable analytical information?
2. How can historical retail revenue and sales patterns be examined across products, countries, and time periods?
3. How do Pandas, Apache Spark, and Hadoop MapReduce differ in their processing performance?
4. Which forecasting approaches provide better weekly revenue prediction accuracy?
5. How can historical retail analytics, forecasting, anomaly detection, and recommendations be coordinated through an intelligent multi-agent architecture?
6. How can analytical findings be presented through an accessible interactive dashboard?

The proposed framework brings these capabilities together to support retail intelligence and evidence-based decision-making.

---

## 3. Research Objectives

The main objectives are:

### 3.1 Retail Transaction Preprocessing

Acquire the UCI Online Retail dataset and prepare the original transaction records through systematic cleaning and transformation.

### 3.2 Revenue Analytics

Calculate transaction-level revenue and analyse product-wise, country-wise, monthly, and weekly sales information.

### 3.3 Comparative Big Data Processing

Implement equivalent analytical aggregation using Pandas, Apache Spark, and Hadoop MapReduce.

### 3.4 Processing Performance Evaluation

Compare processing execution time and aggregation output consistency across different dataset scales.

### 3.5 Weekly Revenue Forecasting

Develop and evaluate seven statistical and machine learning forecasting models using historical weekly revenue.

### 3.6 Forecasting Model Evaluation

Evaluate model performance using MAE, RMSE, MAPE, sMAPE, MASE, and R².

### 3.7 Interactive Dashboard Development

Integrate analytical findings, forecast comparisons, and processing benchmark results into a Streamlit dashboard.

### 3.8 Proposed Multi-Agent Decision Support

Design a Supervisor Agent-based architecture that coordinates specialised agents for sales analytics, demand forecasting, anomaly detection, recommendations, and report generation.

### 3.9 Reproducible Research

Maintain consistent preprocessing, aggregation, model evaluation, and benchmarking procedures to support experimental reproducibility.

---

## 4. Dataset Description

### 4.1 UCI Online Retail Dataset

The project uses the Online Retail dataset available from the UCI Machine Learning Repository.

| Attribute | Description |
|---|---|
| Dataset name | Online Retail |
| Source | UCI Machine Learning Repository |
| Original records | 541,909 |
| Retained transaction lines | 522,568 |
| Historical period | December 2010 – December 2011 |
| Domain | Retail and E-commerce |
| Data type | Transactional data |
| Original format | Excel |
| Analytical variable | Revenue |

**Dataset source:**

https://archive.ics.uci.edu/dataset/352/online+retail

### 4.2 Dataset Attributes

The dataset contains the following important fields:

| Attribute | Description |
|---|---|
| InvoiceNo | Unique invoice identifier |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Number of products purchased |
| InvoiceDate | Transaction date and time |
| UnitPrice | Price per product unit |
| CustomerID | Customer identification number |
| Country | Customer's country |

### 4.3 Revenue Calculation

Revenue is calculated at the transaction-line level.

\[
R_i = Q_i \times P_i
\]

Where:

- \(R_i\) represents transaction-line revenue.
- \(Q_i\) represents the quantity purchased.
- \(P_i\) represents the unit price in GBP.

The resulting Revenue attribute is used for sales aggregation, geographical analysis, and weekly revenue forecasting.

### 4.4 Dataset Preparation

The original Excel dataset is converted into a structured processing format.

The resulting cleaned transaction dataset is shared across the analytical processing implementations to maintain consistency during framework comparisons.

---

## 5. Data Cleaning and Preprocessing

Data preprocessing ensures that the analytical pipeline operates on valid and consistent retail transaction records.

The original dataset contains duplicate entries, cancelled invoices, invalid quantities, non-positive prices, and non-product stock records.

The following preprocessing operations are applied.

### 5.1 Duplicate Removal

Exact duplicate transaction records are identified and removed to prevent repeated entries from affecting revenue calculations.

### 5.2 Cancelled Invoice Removal

Cancelled invoices are identified through invoice numbers beginning with the character `C`.

These transactions are excluded from the cleaned dataset.

### 5.3 Invalid Quantity Removal

Transactions containing zero or negative quantities are removed.

```python
Quantity > 0
```

### 5.4 Invalid Unit Price Removal

Transactions with zero or negative unit prices are excluded.

```python
UnitPrice > 0
```

### 5.5 Non-Product Record Removal

Non-stock and service-related entries are excluded from product sales analysis.

Examples include:

- POST
- M
- DOT
- BANK CHARGES

### 5.6 Missing Customer Identification

Transactions with missing CustomerID values are retained when the remaining transaction information is valid.

This avoids unnecessarily discarding records that can still contribute to revenue and geographical sales analysis.

### 5.7 Data Type Conversion

Date and numerical fields are converted into appropriate formats to support transaction processing, grouping, and time-series aggregation.

### 5.8 Revenue Generation

A new Revenue attribute is calculated for every retained transaction line.

```python
Revenue = Quantity * UnitPrice
```

### 5.9 Cleaning Output

The preprocessing stage produces:

- Cleaned transaction records.
- Revenue-related attributes.
- Cleaning statistics.
- Cleaning logs.

<text>**Reported cleaning result:**</text>

<text>522,568 retained transaction lines from the original 541,909 records.</text>

---

## 6. Retail Sales Analytics and Aggregation

The retail analytics component extracts meaningful information from the cleaned transaction data.

Transactions are grouped using relevant analytical dimensions, including stock code, country, date, month, and week.

### 6.1 Overall Revenue Analysis

Revenue is aggregated across valid transaction records to calculate overall retail sales performance.

The analysis provides information about:

- Total revenue.
- Invoice activity.
- Customer activity.
- Retained transaction records.
- Historical sales performance.

### 6.2 Product-Wise Revenue Analysis

Transactions are grouped using StockCode to examine product-level sales contribution.

This analysis helps identify products contributing to retail revenue and understand differences in product performance.

### 6.3 Country-Wise Revenue Analysis

Transactions are grouped by Country to examine geographical sales distribution.

The analysis identifies important international markets and compares revenue contribution across geographical regions.

The United Kingdom is considered separately when examining leading international markets.

### 6.4 Monthly Revenue Analysis

Revenue is aggregated by month to identify changes in retail performance across the historical period.

This analysis helps identify high-performing months and variations in sales activity.

### 6.5 Weekly Revenue Analysis

Weekly revenue is generated by grouping transactions into weeks ending on Sundays.

Incomplete weeks are excluded from the forecasting dataset.

The final time-series dataset contains:

- 52 complete weekly observations.
- Weekly periods from 12 December 2010 to 4 December 2011.

Weekly aggregation provides a consistent time-series representation for comparing forecasting models.

### 6.6 Transaction-Level Statistics

The analytical pipeline also examines:

- Total invoice count.
- Unique customer count.
- Retained transaction-line count.
- Transaction quantities.
- Country-wise sales activity.
- Product-related revenue.

---

## 7. System Architecture and Design

The research presents an integrated architecture combining existing retail analytics with a proposed LangGraph-based multi-agent extension.

The architecture consists of two related parts.

**Part A: Implemented Analytical Pipeline**

This includes data acquisition, preprocessing, revenue aggregation, framework comparison, forecasting, evaluation, and dashboard integration.

**Part B: Proposed Agentic AI Extension**

This introduces a Supervisor Agent and five specialised agents that reuse the existing analytical functions.

### 7.1 Implemented Analytical Pipeline

The implemented pipeline performs the following operations:

1. Acquire the original retail dataset.
2. Clean and transform transaction records.
3. Calculate transaction-level revenue.
4. Aggregate revenue across products, countries, and time periods.
5. Process the cleaned dataset using Pandas, Spark, and MapReduce.
6. Compare execution time and aggregation consistency.
7. Generate weekly revenue observations.
8. Train and evaluate forecasting models.
9. Integrate the analytical outputs into Streamlit.

### 7.2 Proposed Supervisor Agent

The Supervisor Agent acts as the central coordinator of the proposed multi-agent system.

Its responsibilities include:

- Interpreting natural-language user requests.
- Identifying the analytical tasks required.
- Selecting the appropriate specialised agents.
- Routing tasks conditionally.
- Maintaining shared workflow state.
- Collecting intermediate agent outputs.
- Combining analytical results into a unified response.

### 7.3 Proposed Specialised Agents

**1. Sales Analysis Agent**

Responsible for analysing:

- Product-wise revenue.
- Country-wise sales.
- Weekly and monthly trends.
- Invoice and customer statistics.
- Overall retail performance.

It reuses the existing retail analytics functions.

**2. Forecasting Agent**

Responsible for:

- Executing forecasting models.
- Analysing historical revenue.
- Comparing forecast performance.
- Producing future revenue estimates.
- Returning forecasting outputs.

**3. Anomaly Detection Agent**

Responsible for identifying unusual revenue patterns and potential sales anomalies.

It can examine unexpected changes in weekly revenue and unusual variations in analytical results.

**4. Recommendation Agent**

Responsible for generating business suggestions based on:

- Historical sales performance.
- Revenue trends.
- Forecasting outputs.
- Detected anomalies.

Recommendations are intended to provide analytical decision support rather than direct inventory or operational control.

**5. Report Agent**

Responsible for organizing analytical findings into structured summaries and reports.

It combines relevant information from other agents into understandable business-oriented outputs.

### 7.4 Proposed Multi-Agent Workflow

```text
              USER QUERY
                   |
                   v
            SUPERVISOR AGENT
                   |
             TASK IDENTIFICATION
                   |
          CONDITIONAL TASK ROUTING
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
     SALES     FORECASTING   ANOMALY
    ANALYSIS      AGENT     DETECTION
       |           |           |
       +-----------+-----------+
                   |
                   v
          RECOMMENDATION AGENT
                   |
                   v
             REPORT AGENT
                   |
                   v
          SHARED WORKFLOW STATE
                   |
                   v
          INTEGRATED RESPONSE
                   |
                   v
           STREAMLIT INTERFACE
```

### 7.5 Shared State and Coordination

The proposed LangGraph architecture uses shared workflow state to maintain:

- Original user query.
- Identified analytical tasks.
- Agent execution information.
- Intermediate analytical results.
- Forecasting outputs.
- Anomaly findings.
- Recommendations.
- Final response.

This design allows multiple specialised agents to contribute to a coordinated analytical workflow.

**Implementation status:** The Supervisor Agent and five specialised agents represent the proposed extension in the research paper. The reported experiments evaluate the underlying analytical pipeline, not a completed multi-agent execution system.

---

## 8. Weekly Revenue Forecasting

The forecasting component estimates future weekly retail revenue using historical observations.

Weekly revenue provides the time-series input for the seven forecasting models.

### 8.1 Forecasting Methodology

The forecasting workflow consists of:

1. Generate weekly revenue observations.
2. Prepare historical time-series data.
3. Construct forecasting features where required.
4. Establish the initial training period.
5. Train the forecasting models.
6. Generate one-step-ahead predictions.
7. Add the newly observed value to the historical training data.
8. Repeat the process across the evaluation period.
9. Calculate forecasting performance metrics.
10. Compare model performance.

### 8.2 Forecasting Feature Engineering

For supervised machine learning models, historical revenue is transformed into predictive features.

The features include:

| Feature | Description |
|---|---|
| Lag 1 | Revenue from the previous week |
| Lag 2 | Revenue from two weeks earlier |
| Lag 3 | Revenue from three weeks earlier |
| Lag 4 | Revenue from four weeks earlier |
| Lag 8 | Revenue from eight weeks earlier |
| Rolling mean | Four-week historical rolling average |
| Rolling standard deviation | Four-week historical revenue variability |
| Sine feature | Cyclical week-of-year representation |
| Cosine feature | Cyclical week-of-year representation |

The cyclical features are calculated as:

\[
S_t = \sin\left(\frac{2\pi w_t}{52}\right)
\]

\[
C_t = \cos\left(\frac{2\pi w_t}{52}\right)
\]

Where \(w_t\) represents the week of the year.

Only historical observations are used when constructing forecasting features to prevent future-data leakage.

### 8.3 Forecasting Models

Seven forecasting approaches are evaluated.

**1. Naive Forecasting**

Uses the previous week's revenue as the forecast for the next week.

\[
\hat{y}_t = y_{t-1}
\]

This acts as the baseline forecasting model.

**2. Four-Week Moving Average**

Calculates the mean revenue of the previous four weeks.

\[
\hat{y}_t =
\frac{1}{4}\sum_{j=1}^{4}y_{t-j}
\]

The approach smooths short-term revenue fluctuations and provides a simple statistical forecasting baseline.

**3. Holt-Winters Exponential Smoothing**

Uses an additive damped trend without a seasonal component.

It models the historical level and trend of weekly revenue using exponential smoothing.

**4. ARIMA(1,1,1)**

Uses an autoregressive integrated moving average model with configuration:

```text
ARIMA(1,1,1)
```

The model is re-estimated at each forecast origin.

**5. Ridge Regression**

Uses regularized linear regression with:

- StandardScaler.
- L2 regularization.
- Alpha = 10.

Historical revenue features are used to estimate the following week's revenue.

**6. Random Forest**

Uses an ensemble of decision trees.

Configuration reported in the paper:

- 300 trees.
- Minimum leaf size of 2.

The ensemble learns relationships between historical revenue features and future weekly revenue.

**7. Gradient Boosting**

Uses sequentially trained decision-tree estimators.

Configuration reported in the paper:

- 200 estimators.
- Maximum tree depth of 2.
- Learning rate of 0.05.

### 8.4 Forecasting Model Configuration

| Model | Configuration |
|---|---|
| Naive | Previous week's revenue |
| Moving Average | Previous four-week mean |
| Holt-Winters ETS | Additive damped trend, no seasonality |
| ARIMA | (1,1,1), re-estimated at each origin |
| Ridge Regression | StandardScaler, alpha = 10 |
| Random Forest | 300 trees, minimum leaf size 2 |
| Gradient Boosting | 200 estimators, depth 2, learning rate 0.05 |

### 8.5 Training and Testing Strategy

The study applies an expanding-window rolling-origin evaluation method.

The procedure is:

1. Start with an initial training window of 26 weeks.
2. Train the forecasting model using the available historical observations.
3. Predict the next week's revenue.
4. Compare the prediction with the actual revenue.
5. Add the newly observed week to the training dataset.
6. Retrain or update the model as applicable.
7. Repeat until 26 one-step-ahead forecasts have been generated.

This approach preserves chronological ordering and prevents future observations from influencing earlier predictions.

---

## 9. Forecasting Model Evaluation

The seven models are evaluated using six standard statistical measures.

### 9.1 Mean Absolute Error (MAE)

Measures the average absolute difference between actual and predicted revenue.

\[
MAE = \frac{1}{n}\sum_{t=1}^{n}|y_t-\hat{y}_t|
\]

A lower MAE indicates better prediction accuracy.

### 9.2 Root Mean Squared Error (RMSE)

Measures the square root of the mean squared prediction error.

\[
RMSE =
\sqrt{\frac{1}{n}\sum_{t=1}^{n}(y_t-\hat{y}_t)^2}
\]

RMSE penalises larger prediction errors more strongly.

### 9.3 Mean Absolute Percentage Error (MAPE)

Measures prediction errors relative to actual revenue.

\[
MAPE =
\frac{100}{n}\sum_{t=1}^{n}
\left|\frac{y_t-\hat{y}_t}{y_t}\right|
\]

### 9.4 Symmetric Mean Absolute Percentage Error (sMAPE)

Provides a symmetric percentage-based measure of forecasting error using actual and predicted values.

### 9.5 Mean Absolute Scaled Error (MASE)

Compares forecasting errors with a reference naive forecasting error.

A MASE below 1 indicates better performance than the selected naive reference.

The research scales MASE using the naive forecast error from the initial training window.

### 9.6 Coefficient of Determination (R²)

Measures how much of the variation in actual revenue is explained by the model predictions relative to the evaluation-set mean baseline.

### 9.7 Statistical Significance Testing

A one-sided Wilcoxon signed-rank test compares paired absolute forecasting errors between the four-week Moving Average model and the Naive baseline.

The significance level is:

\[
\alpha = 0.05
\]

The reported p-value is 0.0825, which is greater than 0.05.

Therefore, although the Moving Average model achieved lower forecast errors, its improvement was not statistically significant at the conventional 5% significance level.

---

## 10. Comparative Big Data Processing

The project evaluates the processing performance of three frameworks using equivalent retail transaction aggregation operations.

The purpose is to examine differences in execution time and output consistency.

### 10.1 Pandas Processing

Pandas provides the single-machine processing baseline.

It performs:

- Dataset loading.
- Transaction processing.
- Revenue aggregation.
- Product-wise grouping.
- Country-wise grouping.
- Time-based aggregation.
- Reference output generation.
- Execution-time measurement.

The Pandas implementation serves as the reference for validating the other processing approaches.

### 10.2 Apache Spark Processing

Apache Spark performs data processing using its DataFrame API through PySpark.

The implementation supports:

- Loading cleaned transaction records.
- DataFrame transformations.
- Grouped revenue aggregation.
- Analytical output generation.
- Execution-time measurement.
- Comparison with Pandas aggregation results.

Spark is evaluated to understand the computational overhead and processing characteristics of distributed-style DataFrame execution.

### 10.3 Hadoop MapReduce Processing

Hadoop MapReduce uses the mapper and reducer programming model.

The implementation uses Python mapper and reducer operations through a local streaming runner.

**Mapper Stage**

The mapper reads transaction records and generates intermediate key-value pairs for the required analytical grouping.

**Reducer Stage**

The reducer combines intermediate values belonging to the same key and calculates the corresponding aggregated results.

The paper specifically reports local streaming execution rather than execution on a distributed Hadoop cluster.

Therefore, the measured results must not be interpreted as actual multi-node Hadoop cluster performance.

### 10.4 Processing Framework Comparison

| Framework | Processing approach | Evaluation purpose |
|---|---|---|
| Pandas | Single-machine processing | Baseline aggregation |
| Apache Spark | DataFrame-based processing | Spark processing comparison |
| Hadoop MapReduce | Mapper and reducer operations | Batch-processing comparison |

### 10.5 Dataset Scaling

The benchmark uses three dataset scales:

| Dataset scale | Description |
|---|---|
| 1× | Original cleaned dataset |
| 5× | Five replicated copies |
| 10× | Ten replicated copies |

The larger datasets are generated by duplicating existing cleaned transaction records.

These experiments examine processing behaviour under increasing input volumes. They do not represent additional independent retail transactions.

### 10.6 Benchmarking Methodology

The comparison follows these stages:

1. Prepare the cleaned transaction dataset.
2. Generate the required dataset scale.
3. Execute the equivalent aggregation using Pandas.
4. Execute the corresponding aggregation using Spark.
5. Execute the corresponding MapReduce operation.
6. Measure processing execution time.
7. Compare aggregated outputs against the Pandas reference.
8. Analyse differences across the supported dataset scales.

### 10.7 Output Consistency Validation

Pandas acts as the reference implementation.

The aggregated results produced by Spark and MapReduce are compared with the Pandas output to verify that equivalent operations produce consistent analytical results.

### 10.8 Experimental Processing Findings

The reported experimental environment produced the following processing-time ranking:

1. Pandas – Fastest.
2. Apache Spark – Second.
3. Hadoop MapReduce – Third.

This demonstrates that distributed processing frameworks do not necessarily outperform single-machine processing on relatively small datasets.

Framework initialisation, execution overhead, data loading, and available computational resources influence measured performance.

The results are specific to the experimental environment and should not be interpreted as universal framework rankings.

---

## 11. Experimental Results and Analysis

This section summarises the major quantitative findings reported in the research paper.

### 11.1 Overall Retail Analytics Results

| Analytical measure | Reported result |
|---|---:|
| Original transaction records | 541,909 |
| Retained transaction lines | 522,568 |
| Total revenue | £10,247,905 |
| Total invoices | 19,773 |
| Unique customers | 4,334 |
| Weekly observations | 52 |

The analysis identifies November as the highest-revenue month in the examined historical period.

The Netherlands and EIRE are identified among the leading international markets when the United Kingdom is excluded.

### 11.2 Forecasting Performance Results

The following table reproduces the forecasting results reported in the research paper.

| Model | MAE (£) | RMSE (£) | MAPE (%) | sMAPE (%) | MASE | R² |
|---|---:|---:|---:|---:|---:|---:|
| Moving Average (4w) | 34,133 | 48,594 | 14.37 | 15.33 | 0.759 | 0.536 |
| ARIMA (1,1,1) | 40,153 | 54,025 | 16.61 | 18.48 | 0.893 | 0.427 |
| Holt-Winters ETS | 40,389 | 55,778 | 16.75 | 19.20 | 0.898 | 0.389 |
| Random Forest | 40,765 | 55,540 | 16.97 | 18.70 | 0.907 | 0.394 |
| Ridge Regression | 41,365 | 59,459 | 17.30 | 19.25 | 0.920 | 0.306 |
| Naive | 44,031 | 56,392 | 19.89 | 20.12 | 0.979 | 0.376 |
| Gradient Boosting | 48,227 | 63,599 | 20.40 | 22.24 | 1.073 | 0.206 |

### 11.3 Best Forecasting Model

The four-week Moving Average achieved the lowest reported:

- MAE: £34,133.
- RMSE: £48,594.
- MAPE: 14.37%.
- sMAPE: 15.33%.
- MASE: 0.759.

It also achieved the highest reported R² of 0.536 among the evaluated models.

Compared with the Naive baseline, the Moving Average reduced MAE by approximately 22.5%.

However, the Wilcoxon signed-rank test produced:

\[
p = 0.0825
\]

Since this is greater than 0.05, the observed improvement is not statistically significant at the 5% level.

The residual analysis also indicates that the Moving Average tends to underpredict revenue during periods of high increase.

### 11.4 Four-Week Future Revenue Forecast

The research additionally uses the Random Forest model to estimate revenue for the next four weeks.

<text>**Reported total predicted revenue: £1,284,626.**</text>

This is a future forecasting output and should be distinguished from the historical revenue total.

### 11.5 Processing Performance Results

The research reports the following qualitative performance ranking:

| Rank | Processing framework | Reported observation |
|---|---|---|
| 1 | Pandas | Fastest processing time |
| 2 | Apache Spark | Slower than Pandas |
| 3 | Hadoop MapReduce | Slowest among the three |

MapReduce was executed through a local streaming application rather than a distributed cluster.

### 11.6 Overall Experimental Interpretation

The experiments demonstrate three important findings:

1. A simple four-week Moving Average can outperform more complex forecasting models on limited historical retail data.
2. Distributed processing frameworks introduce overhead that may make them slower than Pandas for relatively small datasets.
3. Consistent preprocessing, equivalent aggregation operations, and chronological forecasting evaluation are essential for meaningful comparisons.

---

## 12. Interactive Streamlit Dashboard

The project integrates its analytical outputs through a Streamlit-based interactive dashboard.

The dashboard presents the historical retail analysis, forecasting results, and processing performance information through a unified interface.

### 12.1 Dashboard Objectives

The dashboard is designed to:

- Present overall retail performance.
- Display revenue summaries.
- Explore invoice and customer information.
- Visualise product-wise sales.
- Examine geographical sales distributions.
- Display weekly revenue trends.
- Compare actual and predicted revenue.
- Present future revenue forecasting.
- Compare processing framework performance.

### 12.2 Dashboard Components

**Retail Performance Overview**

Displays important analytical indicators such as total revenue, invoices, customers, and retained transaction lines.

**Sales Analytics**

Provides product-wise, country-wise, and time-based revenue analysis.

**Weekly Revenue Trends**

Visualises changes in historical weekly revenue.

**Forecasting Analysis**

Presents actual versus predicted revenue and compares the evaluated forecasting models.

**Future Revenue Forecast**

Displays the four-week Random Forest forecast.

**Processing Benchmarking**

Presents processing-time comparisons and information about the evaluated frameworks.

### 12.3 Dashboard Figures in the Research Paper

The research paper includes:

- **Figure 2:** Integrated Streamlit dashboard showing retail sales analytics and forecasting results.
- **Figure 3(a):** Weekly revenue.
- **Figure 3(b):** Actual versus forecast.
- **Figure 3(c):** Four-week future revenue forecast.

These visualisations connect the dashboard presentation with the experimental findings.

### 12.4 Launching the Dashboard

```bash
streamlit run app/dashboard.py
```

After execution, Streamlit displays a local application URL that can be opened in a web browser.

---

## 13. Project Directory Structure

The repository separates the dashboard, dataset files, source modules, and analytical outputs.

```text
Retail-Intelligence-Agentic-AI/
│
├── app/
│   └── dashboard.py
│
├── data/
│   ├── online_retail_raw.csv
│   ├── online_retail_clean.csv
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

**Directory and file descriptions**

| Directory / File | Responsibility |
|---|---|
| `app/` | Streamlit dashboard |
| `data/` | Original, cleaned, and generated transaction datasets |
| `results/` | Cleaning logs, analytics, forecast outputs, and benchmark results |
| `src/` | Core preprocessing, analytics, forecasting, and benchmarking modules |
| `src/mapreduce/` | Python mapper and reducer programs |
| `requirements.txt` | Python dependencies |
| `run_pipeline.py` | Main analytical pipeline entry point |
| `README.md` | Project documentation |
| `.gitignore` | Git exclusion rules |

The exact generated files may vary depending on the execution stage. The directory structure above describes the logical organisation of the analytical project.

The proposed LangGraph agents should be considered a separate extension unless corresponding implementation modules are added to the repository.

---

## 14. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning and single-machine analytics |
| Apache Spark | Data processing and aggregation |
| PySpark | Python interface for Spark |
| Hadoop MapReduce | Mapper and reducer processing model |
| Hadoop Streaming | Python-based MapReduce interface |
| Scikit-learn | Machine learning forecasting |
| Statsmodels | Statistical time-series forecasting |
| NumPy | Numerical computation |
| Streamlit | Interactive dashboard |
| Matplotlib | Data visualisation |
| Plotly | Interactive charts, where used |
| Git | Version control |
| GitHub | Repository hosting and documentation |
| LangGraph | Proposed multi-agent workflow orchestration |

The use of LangGraph in the proposed architecture should not be interpreted as evidence that the agentic extension was implemented in the reported experiments.

---

## 15. Installation and Environment Setup

### 15.1 Prerequisites

The following software is required for the corresponding project components:

- Python 3.x compatible with the project dependencies.
- Java compatible with the selected Spark and PySpark versions.
- PySpark and Apache Spark dependencies.
- Apache Hadoop for actual Hadoop Streaming execution.
- Git for version control.

The exact software versions should be checked against the project's dependency configuration.

### 15.2 Clone the Repository

```bash
git clone https://github.com/yashukd24/Retail-Intelligence-Agentic-AI.git
```

Navigate into the repository:

```bash
cd Retail-Intelligence-Agentic-AI
```

### 15.3 Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python -m venv venv
source venv/bin/activate
```

### 15.4 Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 15.5 Verify Python

```bash
python --version
```

### 15.6 Verify Java

```bash
java -version
```

Java must be compatible with the installed Spark configuration.

---

## 16. Project Execution Guide

The project contains a main pipeline entry point and individual analytical modules.

### 16.1 Execute the Complete Analytical Pipeline

```bash
python run_pipeline.py
```

This is the intended entry point for coordinating the configured data acquisition, preprocessing, processing, forecasting, and benchmarking stages.

### 16.2 Prepare the Dataset Manually

If automatic dataset acquisition is unavailable, download the Online Retail dataset from:

https://archive.ics.uci.edu/dataset/352/online+retail

Run the data acquisition script:

```bash
python src/get_data.py --xlsx "Online Retail.xlsx"
```

Then execute the configured pipeline:

```bash
python run_pipeline.py
```

### 16.3 Run Benchmarking Separately

```bash
python src/benchmark.py
```

### 16.4 Run Benchmarking Without Spark

```bash
python src/benchmark.py --no-spark
```

### 16.5 Run Benchmarking with Supported Dataset Scales

The research evaluates 1×, 5×, and 10× datasets.

```bash
python src/benchmark.py --scales 1 5 10
```

### 16.6 Repeat Benchmark Experiments

```bash
python src/benchmark.py --repeats 3
```

### 16.7 Run with Synthetic Sample Data

```bash
python run_pipeline.py --sample
```

Synthetic data can be used for development and testing.

However, synthetic-data results must not be presented as experimental findings from the original UCI Online Retail dataset.

### 16.8 Launch the Dashboard

```bash
streamlit run app/dashboard.py
```

**Execution note:** The commands above describe the expected project execution interface. Optional arguments and individual script capabilities should be verified against the actual checked-out source code and its command-line help.

---

## 17. Hadoop MapReduce Execution Considerations

The research evaluates MapReduce using a local streaming runner.

It does not report a multi-node Hadoop cluster experiment.

The distinction is important for correctly interpreting the results.

### 17.1 Local Streaming Execution

The local streaming implementation executes the mapper and reducer programs through the project's MapReduce runner.

Its purpose is to evaluate the mapper/reducer processing approach and compare aggregation results with the Pandas reference.

### 17.2 Actual Hadoop Streaming

For further experimentation, the Python mapper and reducer programs can be configured to execute through Hadoop Streaming in a properly configured Hadoop environment.

The following describes an optional Hadoop execution setup, not the environment used for the paper's reported benchmark.

### 17.3 Configure Hadoop

Configure the Hadoop installation path.

```bash
export HADOOP_HOME=/path/to/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
```

Verify installation:

```bash
hadoop version
```

### 17.4 Start Hadoop Services

For a configured pseudo-distributed environment:

```bash
start-dfs.sh
start-yarn.sh
```

### 17.5 Prepare the HDFS Input Directory

```bash
hdfs dfs -mkdir -p /retail
```

Upload the cleaned transaction dataset:

```bash
hdfs dfs -put data/online_retail_clean.csv /retail/input.csv
```

### 17.6 Execute Hadoop Streaming

The following is an example command for an appropriately configured Hadoop installation:

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
-files src/mapreduce/mapper.py,src/mapreduce/reducer.py \
-mapper mapper.py \
-reducer reducer.py \
-input /retail/input.csv \
-output /retail/out
```

### 17.7 View Generated Results

```bash
hdfs dfs -cat /retail/out/part-*
```

Actual execution requires the appropriate Hadoop configuration, Streaming JAR, executable Python scripts, and compatible input format.

**Research distinction:** The above Hadoop configuration describes a possible future execution environment. The reported research benchmark used local streaming execution.

---

## 18. Experimental Evaluation and Reproducibility

Reproducibility is important for ensuring that processing and forecasting comparisons are meaningful.

### 18.1 Dataset Consistency

The same cleaned dataset should be used across Pandas, Spark, and MapReduce implementations.

Equivalent analytical operations should be applied to ensure a fair comparison.

### 18.2 Processing Performance

The benchmark evaluates:

- Dataset scale.
- Framework execution time.
- Aggregation output.
- Output consistency.
- Processing configuration.

### 18.3 Dataset Scaling

The 5× and 10× datasets are generated through record duplication.

They are used to investigate processing behaviour under larger input volumes rather than to represent new independent retail observations.

### 18.4 Forecasting Reproducibility

The forecasting evaluation follows:

- 52 weekly observations.
- An initial 26-week training window.
- 26 one-step-ahead evaluation forecasts.
- Expanding-window rolling-origin validation.
- Historical-only feature generation.

### 18.5 Statistical Evaluation

The six reported forecasting metrics are calculated using the same evaluation period.

The Wilcoxon signed-rank comparison is used to assess whether the Moving Average improvement over the Naive baseline is statistically significant.

### 18.6 Environment Documentation

For future benchmarking and reproduction, record:

- Processor model.
- Number of CPU cores.
- Available RAM.
- Operating system.
- Python version.
- Java version.
- Apache Spark version.
- Hadoop version, if actual Hadoop execution is performed.

### 18.7 Reporting Considerations

The following distinctions must be maintained:

1. Original UCI dataset results versus synthetic-data results.
2. Local streaming MapReduce versus actual Hadoop cluster execution.
3. Implemented analytical pipeline versus proposed agentic architecture.
4. Historical revenue versus predicted future revenue.
5. Lower forecasting error versus statistically significant improvement.

---

## 19. Key Features

The project incorporates the following features:

### Retail Analytics

- UCI Online Retail dataset integration.
- Automated data acquisition and conversion.
- Transaction preprocessing.
- Duplicate and cancelled invoice removal.
- Invalid quantity and price filtering.
- Transaction-level revenue calculation.
- Product-wise sales analysis.
- Country-wise revenue analysis.
- Monthly and weekly revenue aggregation.
- Invoice and customer statistics.

### Big Data Processing

- Pandas single-machine processing.
- Apache Spark DataFrame processing.
- Hadoop MapReduce mapper and reducer implementation.
- Multiple dataset scaling configurations.
- Execution-time benchmarking.
- Aggregation output consistency validation.

### Demand Forecasting

- Naive forecasting.
- Four-week Moving Average.
- Holt-Winters Exponential Smoothing.
- ARIMA(1,1,1).
- Ridge Regression.
- Random Forest.
- Gradient Boosting.
- Expanding-window rolling-origin evaluation.
- One-step-ahead prediction.
- Six forecasting evaluation metrics.
- Four-week future revenue estimation.

### Visualization and Decision Support

- Streamlit analytical dashboard.
- Historical sales visualisation.
- Actual versus predicted revenue.
- Future revenue forecast visualisation.
- Forecasting model comparison.
- Processing framework comparison.

### Proposed Agentic AI

- Supervisor Agent architecture.
- Five specialised analytical agents.
- Conditional task routing.
- Shared workflow state.
- Collaborative retail intelligence.
- Integrated analytical reporting.

---

## 20. Research Limitations

The following limitations are considered when interpreting the experimental results.

### 20.1 Historical Dataset

The UCI Online Retail dataset covers December 2010 to December 2011. Its historical sales patterns may not represent current retail market conditions.

### 20.2 Limited Forecasting Observations

The weekly revenue dataset contains 52 complete observations.

This limits the historical information available for training and evaluating forecasting models.

### 20.3 Dataset Replication

The scaled benchmark datasets are created through record duplication.

They increase input volume but do not introduce independent retail purchasing behaviour.

### 20.4 Local MapReduce Execution

The research uses a local streaming runner rather than a distributed Hadoop cluster.

Consequently, the reported processing times do not represent actual multi-node Hadoop cluster performance.

### 20.5 Processing Environment

Processing performance depends on hardware, memory availability, framework initialisation, software versions, and execution configuration.

### 20.6 Forecasting Uncertainty

Revenue forecasting is based on historical observations and does not independently incorporate external factors such as:

- Holidays.
- Promotional campaigns.
- Economic changes.
- Market conditions.
- Supply-chain disruptions.
- Inventory availability.

### 20.7 Agentic AI Implementation

The LangGraph-based multi-agent architecture is proposed as an extension of the analytical pipeline. Its complete implementation and experimental evaluation are outside the reported results.

### 20.8 Business Decision Support

The proposed system uses historical transactional information. It does not directly establish real-time inventory availability or automated operational control.

---

## 21. Future Enhancements

The research identifies several opportunities for extending the existing framework.

### 21.1 Implementation of the Multi-Agent System

Implement the proposed LangGraph architecture with a Supervisor Agent and five specialised agents.

### 21.2 Automated Retail Analytics

Enable natural-language requests for sales analysis, forecasting, and analytical reporting.

### 21.3 Advanced Forecasting Models

Explore more advanced forecasting methods and improve predictive performance through appropriate model selection and hyperparameter tuning.

### 21.4 External Variable Integration

Incorporate external information such as holidays, promotional campaigns, and seasonal business factors into forecasting models.

### 21.5 Improved Anomaly Detection

Introduce additional methods for identifying unusual revenue changes and unexpected transaction patterns.

### 21.6 Business Recommendation Enhancement

Develop more comprehensive recommendations using sales trends, forecasting results, and anomaly insights.

### 21.7 Distributed Processing Deployment

Evaluate Spark and Hadoop on multi-node environments to investigate actual distributed processing performance.

### 21.8 Real-Time Data Processing

Extend the current historical batch-processing pipeline to support real-time retail transaction analytics.

### 21.9 Product-Level Demand Forecasting

Extend weekly revenue forecasting to individual products and product categories.

### 21.10 Enhanced Dashboard

Improve the dashboard with additional interactive visualisations, analytical summaries, and integrated agent-generated reports.

---

## 22. Research Contribution

The research combines three major areas of retail intelligence.

### 22.1 Integrated Retail Analytics

The project develops a structured analytical pipeline for transaction preprocessing, revenue calculation, product analysis, country analysis, and weekly sales aggregation.

### 22.2 Comparative Big Data Processing

The research implements and compares three different processing approaches:

- Pandas.
- Apache Spark.
- Hadoop MapReduce.

The evaluation considers processing execution time and aggregation output consistency.

### 22.3 Comparative Revenue Forecasting

Seven forecasting approaches are evaluated through expanding-window rolling-origin validation.

The four-week Moving Average achieves the lowest reported forecast errors, demonstrating the competitiveness of simple statistical models on limited historical data.

### 22.4 Proposed Multi-Agent Decision Support

The research proposes a Supervisor Agent coordinating five specialised agents to combine existing retail analytics and forecasting functions into a collaborative decision-support workflow.

### 22.5 Interactive Analytical Presentation

The Streamlit dashboard provides a unified interface for exploring historical sales information, forecasting results, and processing performance.

Together, these contributions demonstrate how retail analytics, big data processing, forecasting, and agentic system design can be integrated into a unified retail intelligence framework.

---

## 23. References and Technical Documentation

### Dataset

1. UCI Machine Learning Repository – Online Retail Dataset.

   https://archive.ics.uci.edu/dataset/352/online+retail

### Big Data Processing

2. Apache Hadoop Documentation.

   https://hadoop.apache.org/docs/

3. Apache Spark Documentation.

   https://spark.apache.org/docs/latest/

4. PySpark Documentation.

   https://spark.apache.org/docs/latest/api/python/

5. Pandas Documentation.

   https://pandas.pydata.org/docs/

### Forecasting and Machine Learning

6. Scikit-learn Documentation.

   https://scikit-learn.org/stable/

7. Statsmodels Documentation.

   https://www.statsmodels.org/stable/

8. NumPy Documentation.

   https://numpy.org/doc/

### Agentic AI and Workflow Orchestration

9. LangGraph Documentation.

   https://docs.langchain.com/oss/python/langgraph/overview

### Visualization

10. Streamlit Documentation.

    https://docs.streamlit.io/

11. Matplotlib Documentation.

    https://matplotlib.org/stable/

12. Plotly Documentation.

    https://plotly.com/python/

---

## 24. GitHub Repository

**Repository Name:** Retail-Intelligence-Agentic-AI

**GitHub Repository:**

https://github.com/yashukd24/Retail-Intelligence-Agentic-AI

The repository contains the implementation and supporting files for the retail intelligence analytical pipeline.

The main project components include:

- Dataset acquisition and preprocessing.
- Retail analytics and revenue aggregation.
- Pandas processing implementation.
- Apache Spark processing implementation.
- Hadoop MapReduce mapper and reducer programs.
- Forecasting models and evaluation.
- Processing performance benchmarking.
- Streamlit dashboard.
- Dependency configuration.
- Project documentation.

The repository is intended to provide a structured reference for understanding and executing the analytical workflow.

---

## 25. Conclusion

The research, **Agentic AI for Retail Intelligence: Multi-Agent Sales Analytics, Demand Forecasting, and Decision Support**, presents an integrated framework for analysing historical retail transactions, comparing big data processing approaches, evaluating forecasting models, and supporting intelligent retail decision-making.

Using the UCI Online Retail dataset, the analytical pipeline performs transaction preprocessing, revenue calculation, product-wise and country-wise analysis, and weekly revenue aggregation.

The comparative processing experiments evaluate Pandas, Apache Spark, and Hadoop MapReduce. The results show that Pandas achieved the lowest processing time in the reported environment, followed by Spark and MapReduce.

Seven forecasting models are evaluated using an expanding-window rolling-origin strategy. The four-week Moving Average produces the lowest reported MAE of £34,133 and MASE of 0.759. However, its improvement over the Naive baseline is not statistically significant at the 5% level.

The Streamlit dashboard integrates the analytical results and provides an accessible interface for exploring sales trends, forecasting outputs, and processing performance.

Finally, the research proposes a LangGraph-based multi-agent architecture comprising a Supervisor Agent and five specialised agents. This architecture provides a direction for extending conventional retail analytics into collaborative, intelligent decision support.

Overall, the research demonstrates the potential of combining big data technologies, statistical forecasting, machine learning, interactive visualisation, and Agentic AI architecture to transform historical retail transactions into meaningful business insights.

---

**Research Project Title:** Agentic AI for Retail Intelligence: Multi-Agent Sales Analytics, Demand Forecasting, and Decision Support

**Research Domain:** Big Data Analytics, Retail Intelligence, Machine Learning, Demand Forecasting, and Agentic AI

**Programming Language:** Python

**Dataset:** UCI Online Retail Dataset

**Processing Frameworks:** Pandas, Apache Spark, and Hadoop MapReduce

**Forecasting Models:** Naive, Moving Average, Holt-Winters, ARIMA, Ridge Regression, Random Forest, and Gradient Boosting

**Dashboard:** Streamlit

**Proposed Agentic Framework:** LangGraph

**GitHub Repository:** https://github.com/yashukd24/Retail-Intelligence-Agentic-AI
