
from pathlib import Path
from pyspark.sql import SparkSession


def load_olist_data(spark):
    """
    Load the eight selected Olist CSV datasets into Spark DataFrames.
    """

    # Locate the main project directory
    project_dir = Path(__file__).resolve().parent.parent

    # Define the raw dataset directory
    raw_data_dir = project_dir / "data" / "raw"

    # Define the eight selected CSV files
    dataset_files = {
        "customers": "olist_customers_dataset.csv",
        "orders": "olist_orders_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "payments": "olist_order_payments_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv",
        "products": "olist_products_dataset.csv",
        "sellers": "olist_sellers_dataset.csv",
        "category_translation": "product_category_name_translation.csv"
    }

    # Store the loaded Spark DataFrames
    dataframes = {}

    print("\nStarting Olist dataset ingestion...")
    print("=" * 60)

    for table_name, file_name in dataset_files.items():

        file_path = raw_data_dir / file_name

        # Check whether the CSV file exists
        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset file not found: {file_path}"
            )

        # Read CSV file into a Spark DataFrame
        df = (
            spark.read
            .format("csv")
            .option("header", "true")
            .option("inferSchema", "true")
            .option("mode", "PERMISSIVE")
            .option("quote", '"')
            .option("escape", '"')
            .option("multiLine", "true")
            .load(str(file_path))
        )

        dataframes[table_name] = df

        print(f"\nDataset loaded: {table_name}")
        print(f"File name: {file_name}")
        print(f"Number of records: {df.count()}")
        print(f"Number of columns: {len(df.columns)}")

    print("\n" + "=" * 60)
    print("All eight Olist datasets loaded successfully.")

    return dataframes


if __name__ == "__main__":

    # Import the Spark session creation function
    from spark_session import create_spark_session

    # Create Spark session
    spark = create_spark_session()

    try:
        # Load all datasets
        olist_data = load_olist_data(spark)

        # Display the schema of each dataset
        print("\nDATASET SCHEMAS")
        print("=" * 60)

        for table_name, df in olist_data.items():
            print(f"\nSchema: {table_name}")
            df.printSchema()

    finally:
        # Stop Spark session
        spark.stop()
        print("\nSpark session stopped successfully.")
