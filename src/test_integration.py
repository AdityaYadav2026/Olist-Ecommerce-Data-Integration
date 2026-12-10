
from spark_session import create_spark_session
from ingestion import load_olist_data
from preprocessing import preprocess_olist_data
from integration import integrate_olist_data


def main():

    spark = create_spark_session()

    try:
        # Load raw datasets
        raw_data = load_olist_data(spark)

        # Preprocess datasets
        cleaned_data = preprocess_olist_data(raw_data)

        # Integrate datasets
        integrated_data = integrate_olist_data(cleaned_data)

        # Check final schemas
        print("\nINTEGRATED DATASET SCHEMAS")
        print("=" * 60)

        for name, df in integrated_data.items():
            print(f"\n{name.upper()} SCHEMA")
            df.printSchema()

    finally:
        spark.stop()
        print("\nSpark session stopped successfully.")


if __name__ == "__main__":
    main()
