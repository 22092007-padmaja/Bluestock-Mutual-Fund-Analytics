
-- ==========================================
-- BLUESTOCK MUTUAL FUND ANALYTICS
-- 10 ANALYTICAL SQL QUERIES
-- ==========================================


-- 1. TOP 5 FUNDS BY AUM

SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. AVERAGE NAV PER MONTH

SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY strftime('%Y-%m', date)
ORDER BY month;


-- 3. SIP YEAR-ON-YEAR GROWTH

SELECT
    strftime('%Y-%m', month) AS month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_monthly_sip_inflows
ORDER BY month;


-- 4. TRANSACTIONS BY STATE

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. FUNDS WITH EXPENSE RATIO BELOW 1%

SELECT
    f.scheme_name,
    f.fund_house,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct ASC;


-- 6. TRANSACTIONS BY TRANSACTION TYPE

SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY transaction_count DESC;


-- 7. NUMBER OF SCHEMES BY FUND HOUSE

SELECT
    fund_house,
    COUNT(*) AS total_schemes
FROM dim_fund
GROUP BY fund_house
ORDER BY total_schemes DESC;


-- 8. FUND DISTRIBUTION BY RISK GRADE

SELECT
    risk_grade,
    COUNT(*) AS number_of_funds
FROM fact_performance
GROUP BY risk_grade
ORDER BY number_of_funds DESC;


-- 9. AVERAGE RETURNS BY FUND CATEGORY

SELECT
    f.category,
    ROUND(AVG(p.return_1yr_pct), 2) AS avg_1yr_return,
    ROUND(AVG(p.return_3yr_pct), 2) AS avg_3yr_return,
    ROUND(AVG(p.return_5yr_pct), 2) AS avg_5yr_return
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
GROUP BY f.category
ORDER BY avg_3yr_return DESC;


-- 10. PORTFOLIO SECTOR ALLOCATION

SELECT
    sector,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;
