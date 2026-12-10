
from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from pyspark.sql.types import StringType


def preprocess_olist_data(dataframes):
    """
    Clean and preprocess the eight Olist Spark DataFrames.
    """

    cleaned_data = {}

    print("\nStarting Olist data preprocessing...")
    print("=" * 60)

    for table_name, df in dataframes.items():

        # Record the original row count
        original_count = df.count()

        # Remove exact duplicate rows
        df = df.dropDuplicates()

        # Standardise string columns by trimming whitespace
        for column_name, data_type in df.dtypes:
            if data_type == "string":
                df = df.withColumn(
                    column_name,
                    F.when(
                        F.col(column_name).isNotNull(),
                        F.trim(F.col(column_name))
                    ).otherwise(F.lit(None))
                )

        # Convert postcode prefixes to strings
        if table_name == "customers":
            df = df.withColumn(
                "customer_zip_code_prefix",
                F.lpad(
                    F.col("customer_zip_code_prefix").cast("string"),
                    5,
                    "0"
                )
            )

        elif table_name == "sellers":
            df = df.withColumn(
                "seller_zip_code_prefix",
                F.lpad(
                    F.col("seller_zip_code_prefix").cast("string"),
                    5,
                    "0"
                )
            )

        # Handle product category missing values
        if table_name == "products":
            df = df.fillna({
                "product_category_name": "unknown"
            })

        # Standardise payment type text
        if table_name == "payments":
            df = df.withColumn(
                "payment_type",
                F.lower(F.col("payment_type"))
            )

        # Standardise order status text
        if table_name == "orders":
            df = df.withColumn(
                "order_status",
                F.lower(F.col("order_status"))
            )

        # Validate review scores
        if table_name == "reviews":
            df = df.withColumn(
                "review_score",
                F.when(
                    F.col("review_score").between(1, 5),
                    F.col("review_score")
                ).otherwise(None)
            )

        # Validate non-negative financial values
        if table_name == "order_items":
            df = df.withColumn(
                "price",
                F.when(F.col("price") >= 0, F.col("price"))
            ).withColumn(
                "freight_value",
                F.when(
                    F.col("freight_value") >= 0,
                    F.col("freight_value")
                )
            )

        if table_name == "payments":
            df = df.withColumn(
                "payment_value",
                F.when(
                    F.col("payment_value") >= 0,
                    F.col("payment_value")
                )
            )

        # Store the cleaned DataFrame
        cleaned_data[table_name] = df

        # Report preprocessing results
        cleaned_count = df.count()

        print(f"\nDataset: {table_name}")
        print(f"Original records: {original_count}")
        print(f"Records after preprocessing: {cleaned_count}")
        print(f"Exact duplicates removed: {original_count - cleaned_count}")

    print("\n" + "=" * 60)
    print("Olist data preprocessing completed.")

    return cleaned_data
