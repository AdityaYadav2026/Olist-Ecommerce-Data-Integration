
from spark_session import create_spark_session
from ingestion import load_olist_data
from preprocessing import preprocess_olist_data


def main():

    # Create Spark session
    spark = create_spark_session()

    try:
        # Step 1: Load raw datasets
        raw_data = load_olist_data(spark)

        # Step 2: Preprocess datasets
        cleaned_data = preprocess_olist_data(raw_data)

        # Step 3: Display cleaned dataset samples
        print("\nCLEANED DATASET SAMPLES")
        print("=" * 60)

        for table_name, df in cleaned_data.items():

            print(f"\nDataset: {table_name}")
            df.show(5, truncate=False)

        print("\nPreprocessing test completed successfully.")

    finally:
        spark.stop()
        print("\nSpark session stopped successfully.")


if __name__ == "__main__":
    main()
