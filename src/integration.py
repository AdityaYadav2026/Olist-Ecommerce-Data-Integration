
from pyspark.sql import functions as F


def integrate_olist_data(dataframes):
    """
    Integrate the eight preprocessed Olist datasets.

    Creates:
    1. An order-level analytical dataset.
    2. An item-level analytical dataset.
    """

    print("\nStarting Olist data integration...")
    print("=" * 60)

    # Retrieve preprocessed DataFrames
    customers = dataframes["customers"]
    orders = dataframes["orders"]
    items = dataframes["order_items"]
    payments = dataframes["payments"]
    reviews = dataframes["reviews"]
    products = dataframes["products"]
    sellers = dataframes["sellers"]
    categories = dataframes["category_translation"]

    # --------------------------------------------------
    # 1. Aggregate order items to order level
    # --------------------------------------------------

    item_summary = (
        items.groupBy("order_id")
        .agg(
            F.count("*").alias("total_items"),
            F.sum("price").alias("total_item_value"),
            F.sum("freight_value").alias("total_freight_value"),
            F.countDistinct("product_id").alias("unique_products"),
            F.countDistinct("seller_id").alias("unique_sellers")
        )
    )

    # --------------------------------------------------
    # 2. Aggregate payments to order level
    # --------------------------------------------------

    payment_summary = (
        payments.groupBy("order_id")
        .agg(
            F.sum("payment_value").alias("total_payment_value"),
            F.count("*").alias("payment_records"),
            F.max("payment_installments").alias("max_installments"),
            F.countDistinct("payment_type").alias("payment_types_used")
        )
    )

    # --------------------------------------------------
    # 3. Aggregate reviews to order level
    # --------------------------------------------------

    review_summary = (
        reviews.groupBy("order_id")
        .agg(
            F.avg("review_score").alias("average_review_score"),
            F.count("review_score").alias("review_count")
        )
    )

    # --------------------------------------------------
    # 4. Join customers with orders
    # --------------------------------------------------

    order_data = orders.join(
        customers,
        on="customer_id",
        how="left"
    )

    # --------------------------------------------------
    # 5. Join order-level summaries
    # --------------------------------------------------

    order_data = (
        order_data
        .join(item_summary, on="order_id", how="left")
        .join(payment_summary, on="order_id", how="left")
        .join(review_summary, on="order_id", how="left")
    )

    # Calculate delivery duration
    order_data = order_data.withColumn(
        "delivery_days",
        F.datediff(
            F.to_date("order_delivered_customer_date"),
            F.to_date("order_purchase_timestamp")
        )
    )

    # Calculate delivery delay against estimated date
    order_data = order_data.withColumn(
        "delivery_delay_days",
        F.datediff(
            F.to_date("order_delivered_customer_date"),
            F.to_date("order_estimated_delivery_date")
        )
    )

    # --------------------------------------------------
    # 6. Integrate products with category translations
    # --------------------------------------------------

    product_data = products.join(
        categories,
        on="product_category_name",
        how="left"
    )

    # --------------------------------------------------
    # 7. Join item records with product information
    # --------------------------------------------------

    item_data = (
        items
        .join(product_data, on="product_id", how="left")
        .join(sellers, on="seller_id", how="left")
    )

    # --------------------------------------------------
    # 8. Display integration results
    # --------------------------------------------------

    print("\nOrder-level integrated dataset")
    print(f"Records: {order_data.count()}")
    print(f"Columns: {len(order_data.columns)}")

    print("\nItem-level integrated dataset")
    print(f"Records: {item_data.count()}")
    print(f"Columns: {len(item_data.columns)}")

    print("\nOrder-level dataset sample:")
    order_data.show(5, truncate=False)

    print("\nItem-level dataset sample:")
    item_data.show(5, truncate=False)

    print("\nOlist data integration completed.")

    return {
        "order_level": order_data,
        "item_level": item_data
    }
