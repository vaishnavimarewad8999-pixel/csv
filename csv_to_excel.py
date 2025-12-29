import pandas as pd
import argparse
import logging
import sys

# ---------------- Logging Setup ----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- Function ----------------
def convert_csv_to_excel(input_file, output_file):
    try:
        logging.info("Reading CSV file...")
        df = pd.read_csv(input_file)

        # ---- Data Cleaning ----
        logging.info("Cleaning data...")

        # Handle missing values
        df.fillna("N/A", inplace=True)

        # Convert date columns if present
        for col in df.columns:
            if "date" in col.lower():
                df[col] = pd.to_datetime(df[col], errors='coerce')

        # Normalize column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # ---- Export to Excel ----
        logging.info("Writing to Excel file...")
        df.to_excel(output_file, index=False, engine="openpyxl")

        logging.info(f"Conversion successful! File saved as: {output_file}")

    except FileNotFoundError:
        logging.error("Input file not found.")
        sys.exit(1)

    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty.")
        sys.exit(1)

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        sys.exit(1)

# ---------------- CLI Arguments ----------------
def main():
    parser = argparse.ArgumentParser(description="CSV to Excel Converter")
    parser.add_argument("-i", "--input", required=True, help="Input CSV file path")
    parser.add_argument("-o", "--output", required=True, help="Output Excel file path")

    args = parser.parse_args()

    convert_csv_to_excel(args.input, args.output)

# ---------------- Run ----------------
if __name__ == "__main__":
    main()
