
from pathlib import Path


def save_processed_data(spark, integrated_data):
    """
    Save integrated Olist datasets in Parquet format.
    """

    # Locate project directory
    project_dir = Path(__file__).resolve().parent.parent

    # Define processed data directory
    processed_dir = project_dir / "data" / "processed"

    # Create output directory
    processed_dir.mkdir(parents=True, exist_ok=True)

    print("\nStarting ETL data storage...")
    print("=" * 60)

    # Define output datasets
    output_datasets = {
        "order_level": integrated_data["order_level"],
        "item_level": integrated_data["item_level"]
    }

    for dataset_name, df in output_datasets.items():

        output_path = processed_dir / dataset_name

        # Save DataFrame as Parquet
        (
            df.write
            .mode("overwrite")
            .parquet(str(output_path))
        )

        print(f"\nDataset saved: {dataset_name}")
        print(f"Storage format: Parquet")
        print(f"Output location: {output_path}")

    print("\nETL data storage completed successfully.")

    # Verify saved datasets
    print("\nVERIFYING PARQUET DATASETS")
    print("=" * 60)

    for dataset_name in output_datasets:

        input_path = processed_dir / dataset_name

        saved_df = spark.read.parquet(str(input_path))

        print(f"\nDataset: {dataset_name}")
        print(f"Saved records: {saved_df.count()}")
        print(f"Saved columns: {len(saved_df.columns)}")

    return output_datasets
