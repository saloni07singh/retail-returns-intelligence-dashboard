# Retail Returns Intelligence Dashboard

An interactive Python-based retail analytics application for validating transaction datasets, analysing returned orders and identifying regional return patterns.

## Live Demo

**Streamlit Application:** https://retail-returns-intelligence-saloni.streamlit.app/

## Application Preview

![Retail Returns Intelligence Dashboard](dashboard.png)

## Project Overview

Retail Returns Intelligence is a modular data analytics application built using Python, Pandas, Streamlit and Plotly.

Users can upload retail transaction CSV files or explore a built-in synthetic dataset to analyse return patterns across different regions.

## Features

- CSV dataset upload
- Dataset schema validation
- Custom exception handling
- Regional return analysis
- Identification of the highest-return region
- Overall return-rate calculation
- Interactive Plotly visualizations
- Regional filtering
- Transaction explorer
- CSV report download
- Automated unit tests

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Pandas | Data processing |
| Streamlit | Web application |
| Plotly | Interactive charts |
| unittest | Automated testing |
| GitHub | Version control |
| Streamlit Community Cloud | Deployment |

## Project Architecture

```text
retail-returns-intelligence-dashboard/
│
├── app.py
├── analysis.py
├── data_loader.py
├── exceptions.py
├── sample_data.py
├── tests/
│   └── test_analysis.py
├── screenshots/
├── requirements.txt
├── README.md
└── .gitignore
```

## Required CSV Columns

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| region | Retail order region |
| return_status | Returned or Not Returned |

Optional columns can also be included.

## Run Locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Engineering Concepts Demonstrated

- Modular Python architecture
- Separation of concerns
- Type annotations
- Custom exception hierarchies
- Context-managed file handling
- Defensive CSV validation
- Pandas data analysis
- Automated unit testing

## Dataset Disclaimer

The built-in sample dataset is synthetically generated for demonstration and testing. It does not represent actual retail company transactions.

## Future Improvements

- Machine learning-based return prediction
- Customer return behaviour analysis
- Feature engineering
- Return-risk classification
- Model training and evaluation

## Project Information

**Category:** Python / Data Analytics  
**Development Environment:** Google Colab  
**Deployment:** Streamlit Community Cloud  
**Status:** Completed

This is an independent educational project developed for practical learning and portfolio demonstration.
