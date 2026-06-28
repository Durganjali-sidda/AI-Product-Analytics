Neon PostgreSQL
       |
       V
Bronze Layer
---------------------
bronze_ai_usage
       |
       V
Silver Layer
---------------------
silver_user_activity
silver_user_activity_enhanced
       |
       V
Dimension Tables
---------------------
dim_subscription
dim_country
dim_device
dim_traffic_source
dim_engagement
dim_user_status
       |
       V
Fact Table
---------------------
fact_user_activity
       |
       V
Gold Layer
---------------------
gold_executive_kpi
gold_product_kpi
gold_revenue_kpi
gold_retention_kpi
       |
       V
Power BI Dashboard