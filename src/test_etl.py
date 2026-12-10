
from spark_session import create_spark_session
from ingestion import load_olist_data
from preprocessing import preprocess_olist_data
from integration import integrate_olist_data
from etl_pipeline import save_processed_data


def main():

    spark = create_spark_session()

    try:
        # Stage 1: Ingestion
        raw_data = load_olist_data(spark)

        # Stage 2: Preprocessing
        cleaned_data = preprocess_olist_data(raw_data)

        # Stage 3: Integration
        integrated_data = integrate_olist_data(cleaned_data)

        # Stage 4: Save processed datasets
        save_processed_data(spark, integrated_data)

        print("\nComplete ETL pipeline executed successfully.")

    finally:
        spark.stop()
        print("\nSpark session stopped successfully.")


if __name__ == "__main__":
    main()
