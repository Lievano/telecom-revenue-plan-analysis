# Telecom Revenue Plan Analysis — Megaline

## Executive Summary

This project analyzes prepaid telecom usage and revenue for Megaline customers. The goal is to determine which plan, Surf or Ultimate, generates higher monthly revenue and whether revenue patterns differ between the NY-NJ metropolitan area and other regions.

The project is positioned as a **telecom revenue analytics system**, not as a school exercise. It transforms raw operational records into a user-month revenue table and applies statistical testing to support marketing-budget decisions.

## Business Problem

Megaline offers two prepaid plans:

- **Surf**: low monthly fee, lower included allowance, higher overage exposure.
- **Ultimate**: high monthly fee, larger allowance, lower overage rates.

The commercial team needs to know which plan produces more revenue on average and whether regional customer behavior should influence advertising allocation.

## Technical Objective

Build a reproducible analytical pipeline that:

1. Loads raw user, call, message, internet, and plan tables.
2. Applies telecom billing rules.
3. Aggregates usage by user and month.
4. Calculates monthly revenue per customer.
5. Compares usage and revenue distributions by plan.
6. Tests revenue hypotheses using statistically appropriate methods.

## Dataset

The project uses five relational CSV files:

| File | Description |
|---|---|
| `megaline_users.csv` | Customer demographics, city, subscription date, churn date, and plan |
| `megaline_calls.csv` | Call-level records with duration and call date |
| `megaline_messages.csv` | Message-level records by user and date |
| `megaline_internet.csv` | Web-session records with MB used |
| `megaline_plans.csv` | Plan allowances, fees, and overage prices |

## Billing Logic

The revenue model applies the published Megaline billing rules:

- Calls are rounded up individually to the next full minute.
- Monthly internet use is summed and then rounded up to full gigabytes.
- Monthly revenue equals monthly fee plus overage charges for minutes, messages, and data.

## Methodology

### 1. Data Preparation

Dates are parsed into datetime format. Usage events are assigned to billing months. Calls, messages, and internet sessions are aggregated into a canonical user-month table.

### 2. Revenue Engineering

The project calculates:

- monthly call count
- monthly rounded minutes
- monthly SMS count
- monthly MB and GB usage
- plan allowances
- excess minutes, SMS, and GB
- final monthly revenue

### 3. Behavioral Analysis

The analysis compares customer behavior across plans using:

- average monthly minutes
- messages
- internet consumption
- revenue
- variance and standard deviation
- histograms and distribution-level comparisons

### 4. Hypothesis Testing

Two hypotheses are tested:

1. Average revenue differs between Surf and Ultimate customers.
2. Average revenue differs between NY-NJ customers and customers in other regions.

Welch's t-test is used because group sizes and variances are not assumed to be equal.

## Results

| Metric | Result |
|---|---|
| Average monthly revenue, Surf | ~60.71 USD |
| Average monthly revenue, Ultimate | ~72.31 USD |
| Overall average monthly revenue | ~64.35 USD |
| Plan comparison p-value | ~3.17e-15 |
| NY-NJ vs other regions p-value | ~0.034 |

The plan-level test shows strong evidence of a difference in average revenue between Surf and Ultimate.

## Insights

Ultimate has a higher average monthly revenue because of its larger base fee. However, Surf generates meaningful overage revenue because customers exceed lower included limits more frequently.

The NY-NJ regional test suggests a statistically detectable difference, but its practical business impact should be evaluated alongside effect size and market size before reallocating advertising budget.

## Impact

This analysis can support:

- advertising budget allocation by plan
- pricing strategy review
- plan migration campaigns
- customer segmentation
- overage risk monitoring
- regional marketing decisions

## Repository Structure

```text
telecom-revenue-plan-analysis/
├── data/
├── notebooks/
│   ├── project_EN.ipynb
│   └── project_ES.ipynb
├── src/
│   ├── revenue.py
│   └── statistics.py
├── reports/
│   └── figures/
├── README.md
├── README_EN.md
├── README_ES.md
├── docs/
├── requirements.txt
└── .gitignore
```

## How to Run

```bash
pip install -r requirements.txt
jupyter lab notebooks/project_EN.ipynb
```

## Next Steps

1. Add effect-size reporting for revenue differences.
2. Add monthly cohort analysis by signup month.
3. Build retention and plan-upgrade segmentation.
4. Create a dashboard for marketing and pricing teams.
5. Extend the model into revenue forecasting.
