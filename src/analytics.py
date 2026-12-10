
import matplotlib.pyplot as plt
from pathlib import Path
from pyspark.sql import SparkSession


def run_analytics(spark):
    """
    Perform analytical queries on the processed Olist Parquet datasets.
    """

    # Locate the project directory
    project_dir = Path(__file__).resolve().parent.parent

    results_dir = project_dir / "results"
    reports_dir = results_dir / "reports"
    graphs_dir = results_dir / "graphs"

    reports_dir.mkdir(parents=True, exist_ok=True)
    graphs_dir.mkdir(parents=True, exist_ok=True)

    # Define Parquet dataset locations
    processed_dir = project_dir / "data" / "processed"

    order_path = processed_dir / "order_level"
    item_path = processed_dir / "item_level"

    print("\nStarting Spark SQL analytics...")
    print("=" * 60)

    # Load processed Parquet datasets
    order_df = spark.read.parquet(str(order_path))
    item_df = spark.read.parquet(str(item_path))

    # Create temporary SQL views
    order_df.createOrReplaceTempView("orders")
    item_df.createOrReplaceTempView("order_items")

    print("\nParquet datasets loaded successfully.")
    print("Temporary SQL views created:")
    print("- orders")
    print("- order_items")

    # Display dataset information
    print("\nOrder-level dataset:")
    print(f"Records: {order_df.count()}")
    print(f"Columns: {len(order_df.columns)}")

    print("\nItem-level dataset:")
    print(f"Records: {item_df.count()}")
    print(f"Columns: {len(item_df.columns)}")



    # Analysis 1: Monthly order trends
    print("\n1. MONTHLY ORDER TRENDS")
    print("=" * 60)

    monthly_orders = spark.sql("""
        SELECT
            DATE_FORMAT(order_purchase_timestamp, 'yyyy-MM') AS order_month,
            COUNT(DISTINCT order_id) AS total_orders
        FROM orders
        GROUP BY DATE_FORMAT(order_purchase_timestamp, 'yyyy-MM')
        ORDER BY order_month
    """)

    monthly_orders.show(30, truncate=False)


    # Analysis 2: Revenue by Product Category
    print("\n2. REVENUE BY PRODUCT CATEGORY")
    print("=" * 60)

    category_revenue = spark.sql("""
        SELECT
            COALESCE(product_category_name_english, 'unknown') AS product_category,
            ROUND(SUM(price), 2) AS total_revenue,
            COUNT(*) AS total_items_sold
        FROM order_items
        GROUP BY COALESCE(product_category_name_english, 'unknown')
        ORDER BY total_revenue DESC
    """)

    category_revenue.show(20, truncate=False)


    # Analysis 3: Orders by Customer State
    print("\n3. ORDERS BY CUSTOMER STATE")
    print("=" * 60)

    state_orders = spark.sql("""
        SELECT
            customer_state,
            COUNT(DISTINCT order_id) AS total_orders
        FROM orders
        WHERE customer_state IS NOT NULL
        GROUP BY customer_state
        ORDER BY total_orders DESC
    """)

    state_orders.show(30, truncate=False)


   # Analysis 4: Delivery Performance Analysis
    print("\n4. DELIVERY PERFORMANCE ANALYSIS")
    print("=" * 60)

    delivery_performance = spark.sql("""
        SELECT
            COUNT(*) AS total_delivered_orders,
            ROUND(AVG(delivery_days), 2) AS average_delivery_days,
            ROUND(AVG(delivery_delay_days), 2) AS average_delay_days,
            SUM(CASE WHEN delivery_delay_days > 0 THEN 1 ELSE 0 END)
                AS late_deliveries,
            SUM(CASE WHEN delivery_delay_days <= 0 THEN 1 ELSE 0 END)
                AS on_time_or_early_deliveries
        FROM orders
        WHERE delivery_days IS NOT NULL
          AND delivery_delay_days IS NOT NULL
    """)

    delivery_performance.show(truncate=False)


    # Analysis 5. CUSTOMER REVIEW ANALYSIS
    print("\n5. CUSTOMER REVIEW ANALYSIS")
    print("=" * 60)

    review_analysis = spark.sql("""
        SELECT
            ROUND(AVG(average_review_score), 2) AS average_review_score,
            COUNT(*) AS orders_with_reviews,
            SUM(review_count) AS total_reviews
        FROM orders
        WHERE average_review_score IS NOT NULL
    """)

    review_analysis.show(truncate=False)

    review_distribution = spark.sql("""
        SELECT
            average_review_score AS review_score,
            COUNT(*) AS total_orders
        FROM orders
        WHERE average_review_score IS NOT NULL
        GROUP BY average_review_score
        ORDER BY review_score
    """)

    review_distribution.show(truncate=False)


    # Analysis 6. PAYMENT METHOD ANALYSIS
    print("\n6. PAYMENT METHOD ANALYSIS")
    print("=" * 60)

    payments_df = spark.read.option("header", True) \
        .option("inferSchema", True) \
        .csv(str(project_dir / "data" / "raw" / "olist_order_payments_dataset.csv"))

    payments_df.createOrReplaceTempView("payments")

    payment_analysis = spark.sql("""
        SELECT
            payment_type,
            COUNT(*) AS total_payment_records,
            ROUND(SUM(payment_value), 2) AS total_payment_value,
            ROUND(AVG(payment_value), 2) AS average_payment_value
        FROM payments
        GROUP BY payment_type
        ORDER BY total_payment_records DESC
    """)

    payment_analysis.show(truncate=False)


    # Analysis 7. TOP 10 SELLERS BY REVENUE
    print("\n7. TOP 10 SELLERS BY REVENUE")
    print("=" * 60)

    seller_revenue = spark.sql("""
        SELECT
            seller_id,
            ROUND(SUM(price), 2) AS total_revenue,
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(*) AS total_items_sold
        FROM order_items
        WHERE seller_id IS NOT NULL
        GROUP BY seller_id
        ORDER BY total_revenue DESC
        LIMIT 10
    """)

    seller_revenue.show(10, truncate=False)

    #Analysis 8. ORDER STATUS ANALYSIS
    print("\n8. ORDER STATUS ANALYSIS")
    print("=" * 60)

    order_status_analysis = spark.sql("""
        WITH status_counts AS (
            SELECT
                order_status,
                COUNT(*) AS total_orders
            FROM orders
            GROUP BY order_status
        ),
        overall_count AS (
            SELECT COUNT(*) AS all_orders
            FROM orders
        )
        SELECT
            s.order_status,
            s.total_orders,
            ROUND(
                s.total_orders * 100.0 / o.all_orders,
                2
            ) AS percentage
        FROM status_counts s
        CROSS JOIN overall_count o
        ORDER BY s.total_orders DESC
    """)

    order_status_analysis.show(truncate=False)


    # 9. EXPORT ANALYTICAL RESULTS
    print("\n9. EXPORTING ANALYTICAL RESULTS")
    print("=" * 60)

    analysis_results = {
        "monthly_order_trends": monthly_orders,
        "revenue_by_category": category_revenue,
        "orders_by_state": state_orders,
        "delivery_performance": delivery_performance,
        "customer_review_summary": review_analysis,
        "review_distribution": review_distribution,
        "payment_method_analysis": payment_analysis,
        "top_10_sellers": seller_revenue,
        "order_status_analysis": order_status_analysis
    }

    for analysis_name, dataframe in analysis_results.items():

        output_path = reports_dir / f"{analysis_name}.csv"

        pandas_df = dataframe.toPandas()
        pandas_df.to_csv(output_path, index=False)

        print(f"Exported: {analysis_name}.csv")

    print("\nAll analytical results exported successfully.")
    
if __name__ == "__main__":

    spark = (
        SparkSession.builder
        .appName("B142_Olist_Spark_SQL_Analytics")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.sql.adaptive.enabled", "true")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        run_analytics(spark)

        print("\nSpark SQL analytics completed successfully.")

    finally:
        spark.stop()
        print("\nSpark session stopped successfully.")


