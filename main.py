
import subprocess
import sys
from pathlib import Path

from src.spark_session import create_spark_session
from src.ingestion import load_olist_data
from src.preprocessing import preprocess_olist_data
from src.integration import integrate_olist_data
from src.etl_pipeline import save_processed_data
from src.analytics import run_analytics


def main():

    print("\n" + "=" * 60)
    print("B142 - OLIST DATA INTEGRATION PROJECT")
    print("=" * 60)

    spark = create_spark_session()

    try:

        # Step 1: Data ingestion
        print("\nSTEP 1: DATA INGESTION")
        dataframes = load_olist_data(spark)

        # Step 2: Data preprocessing
        print("\nSTEP 2: DATA PREPROCESSING")
        processed_data = preprocess_olist_data(dataframes)

        # Step 3: Data integration
        print("\nSTEP 3: DATA INTEGRATION")
        integrated_data = integrate_olist_data(processed_data)

        # Step 4: ETL and Parquet storage
        print("\nSTEP 4: ETL AND PARQUET STORAGE")
        save_processed_data(spark, integrated_data)

        # Step 5: Spark SQL analytics and CSV exports
        print("\nSTEP 5: SPARK SQL ANALYTICS")
        run_analytics(spark)

        # Step 6: Generate analytical graphs
        print("\nSTEP 6: GENERATING ANALYTICAL GRAPHS")

        graph_script = Path(__file__).parent / "src" / "generate_graphs.py"

        subprocess.run(
            [sys.executable, str(graph_script)],
            check=True
        )

        print("\nAll analytical graphs generated successfully.")

        print("\n" + "=" * 60)
        print("PROJECT PIPELINE COMPLETED SUCCESSFULLY.")
        print("=" * 60)

    except Exception as error:

        print("\nPROJECT PIPELINE FAILED.")
        print(f"Error: {error}")
        raise

    finally:

        spark.stop()
        print("\nSpark session stopped successfully.")


if __name__ == "__main__":
    main()
