# Startup Financial Intelligence Dashboard

This workspace contains the build plan for a Power BI dashboard focused on startup finance analytics.

## Goal

Create an investor-ready finance dashboard that tracks:

- Revenue growth
- Burn rate
- Profit and loss
- Investor metrics
- Cash flow forecasting

## Recommended Report Pages

### 1. Executive Overview

Purpose: give founders and investors a fast view of business health.

Include:

- Total Revenue
- Gross Profit
- Net Profit
- Burn Rate
- Cash Balance
- Runway in Months
- Revenue vs Expense trend

### 2. Revenue Analysis

Purpose: understand where income is coming from.

Include:

- Monthly revenue trend
- Revenue by product
- Revenue by channel
- Revenue by customer segment
- Month-over-month growth

### 3. Profit and Loss

Purpose: show profitability and spending structure.

Include:

- Revenue
- COGS
- Gross Profit
- Operating Expenses
- EBITDA
- Net Profit
- Margin percentages

### 4. Investor Metrics

Purpose: show startup efficiency and unit economics.

Include:

- CAC
- LTV
- Gross Margin %
- Burn Multiple
- Runway
- Customer Growth
- Churn Rate

### 5. Cash Flow Forecast

Purpose: predict cash position and survival horizon.

Include:

- Opening Cash
- Cash In
- Cash Out
- Net Cash Flow
- Forecasted Closing Cash
- 3, 6, and 12 month projections

## Suggested Data Model

Use a star schema.

### Fact Tables

#### `FactRevenue`

- `Date`
- `CustomerID`
- `Product`
- `Channel`
- `RevenueAmount`

#### `FactExpenses`

- `Date`
- `ExpenseCategory`
- `Department`
- `ExpenseAmount`
- `FixedOrVariable`

#### `FactCashFlow`

- `Date`
- `CashIn`
- `CashOut`
- `OpeningCash`
- `ClosingCash`

#### `FactCustomers`

- `Date`
- `NewCustomers`
- `ChurnedCustomers`
- `ActiveCustomers`

### Dimension Tables

#### `DimDate`

- `Date`
- `Year`
- `Quarter`
- `Month`
- `MonthNumber`
- `YearMonth`

#### `DimProduct`

- `Product`
- `ProductCategory`

#### `DimChannel`

- `Channel`

#### `DimExpenseCategory`

- `ExpenseCategory`

#### `DimCustomer`

- `CustomerID`
- `Segment`

## Core DAX Measures

### Revenue

```DAX
Total Revenue =
SUM ( FactRevenue[RevenueAmount] )
```

```DAX
Revenue MoM Growth % =
VAR PrevMonth =
    CALCULATE ( [Total Revenue], DATEADD ( DimDate[Date], -1, MONTH ) )
RETURN
    DIVIDE ( [Total Revenue] - PrevMonth, PrevMonth )
```

### Expenses and Profit

```DAX
COGS =
CALCULATE (
    SUM ( FactExpenses[ExpenseAmount] ),
    FactExpenses[ExpenseCategory] = "COGS"
)
```

```DAX
Total Expenses =
SUM ( FactExpenses[ExpenseAmount] )
```

```DAX
Gross Profit =
[Total Revenue] - [COGS]
```

```DAX
Net Profit =
[Total Revenue] - [Total Expenses]
```

```DAX
Net Profit Margin % =
DIVIDE ( [Net Profit], [Total Revenue] )
```

### Burn Rate and Runway

```DAX
Monthly Burn Rate =
VAR MonthlyProfit = [Net Profit]
RETURN
    IF ( MonthlyProfit < 0, -MonthlyProfit, 0 )
```

```DAX
Current Cash Balance =
MAX ( FactCashFlow[ClosingCash] )
```

```DAX
Runway Months =
DIVIDE ( [Current Cash Balance], [Monthly Burn Rate] )
```

### Investor Metrics

```DAX
New Customers =
SUM ( FactCustomers[NewCustomers] )
```

```DAX
Active Customers =
SUM ( FactCustomers[ActiveCustomers] )
```

```DAX
Churned Customers =
SUM ( FactCustomers[ChurnedCustomers] )
```

```DAX
Sales and Marketing Spend =
CALCULATE (
    SUM ( FactExpenses[ExpenseAmount] ),
    FactExpenses[ExpenseCategory] IN { "Sales", "Marketing" }
)
```

```DAX
CAC =
DIVIDE ( [Sales and Marketing Spend], [New Customers] )
```

```DAX
Gross Margin % =
DIVIDE ( [Gross Profit], [Total Revenue] )
```

```DAX
Average Revenue per Customer =
DIVIDE ( [Total Revenue], [Active Customers] )
```

```DAX
Churn Rate =
DIVIDE ( [Churned Customers], [Active Customers] )
```

```DAX
LTV =
DIVIDE ( [Average Revenue per Customer] * [Gross Margin %], [Churn Rate] )
```

```DAX
Net Burn =
MAX ( 0, -[Net Profit] )
```

```DAX
New ARR =
SUM ( FactRevenue[RevenueAmount] )
```

```DAX
ARR Churn =
CALCULATE (
    SUM ( FactRevenue[RevenueAmount] ),
    FactCustomers[ChurnedCustomers] > 0
)
```

```DAX
Net New ARR =
[New ARR] - [ARR Churn]
```

```DAX
Burn Multiple =
DIVIDE ( [Net Burn], [Net New ARR] )
```

### Cash Flow Forecast

```DAX
Cash In =
SUM ( FactCashFlow[CashIn] )
```

```DAX
Cash Out =
SUM ( FactCashFlow[CashOut] )
```

```DAX
Net Cash Flow =
[Cash In] - [Cash Out]
```

```DAX
Forecast Closing Cash =
VAR LastActualCash =
    CALCULATE (
        MAX ( FactCashFlow[ClosingCash] ),
        FILTER ( ALL ( DimDate ), DimDate[Date] <= MAX ( DimDate[Date] ) )
    )
VAR ForecastFlow =
    [Forecast Net Cash Flow]
RETURN
    LastActualCash + ForecastFlow
```

```DAX
Forecast Net Cash Flow =
VAR RevenueGrowthFactor = 1 + SELECTEDVALUE ( ForecastAssumptions[RevenueGrowthPct], 0 )
VAR ExpenseGrowthFactor = 1 + SELECTEDVALUE ( ForecastAssumptions[ExpenseGrowthPct], 0 )
RETURN
    ([Cash In] * RevenueGrowthFactor) - ([Cash Out] * ExpenseGrowthFactor)
```

## Forecast Assumptions Table

Create a small disconnected table in Power BI for assumptions:

- Revenue growth %
- Expense growth %
- Churn rate %
- Cash collection delay
- Forecast months

This lets users change forecast inputs with slicers.

## Visual Design Recommendations

- Use a dark navy base with teal and green accents
- Highlight negative values in red
- Use KPI cards on the top row
- Keep monthly trend charts consistent across pages
- Add a small "Assumptions" panel on the forecast page
- Use a clean finance font style and minimal clutter

## Implementation Steps

1. Create the date table first.
2. Load revenue, expenses, cash flow, and customer data.
3. Define relationships in a star schema.
4. Add the core DAX measures.
5. Build the Executive Overview page.
6. Add Revenue Analysis and P&L pages.
7. Add Investor Metrics page.
8. Add the Forecast page with assumptions.
9. Test all KPI values against sample totals.
10. Polish formatting, tooltips, and titles.

## Suggested Deliverable for Portfolio Use

If you want this to look strong on a resume or GitHub project page, present it as:

**Startup Financial Intelligence Dashboard**

Tools:

- Power BI
- DAX
- Financial Reporting
- Forecasting

Impact:

- Unified view of revenue, burn, profitability, and runway
- Investor-style decision support dashboard
- Forward-looking cash forecasting
