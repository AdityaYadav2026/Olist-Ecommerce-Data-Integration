
from pyspark.sql import SparkSession


def create_spark_session():
    """
    Create and configure an Apache Spark session
    for the B142 Data Integration project.
    """

    spark = (
        SparkSession.builder
        .appName("B142_Olist_Data_Integration")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.sql.adaptive.enabled", "true")
        .getOrCreate()
    )

    # Configure Spark logging
    spark.sparkContext.setLogLevel("WARN")

    print("Apache Spark session created successfully!")
    print(f"Spark Version: {spark.version}")

    return spark


if __name__ == "__main__":
    spark = create_spark_session()

    # Test Spark execution
    test_df = spark.range(1, 6)

    print("\nSpark execution test:")
    test_df.show()

    spark.stop()
    print("Spark session stopped successfully.")
