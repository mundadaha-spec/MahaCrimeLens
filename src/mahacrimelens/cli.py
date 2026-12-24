import argparse
from .validation import load_and_validate_csv
from .analysis import total_cases, yearly_summary, district_summary

def main():
    parser = argparse.ArgumentParser(description="MahaCrimeLens dataset tools")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "summary"):
        p = sub.add_parser(name)
        p.add_argument("csv_path")
    args = parser.parse_args()

    df = load_and_validate_csv(args.csv_path)
    if args.command == "validate":
        print(f"Valid dataset: {len(df)} rows; {df['district'].nunique()} districts.")
    else:
        print(f"Total cases in file: {total_cases(df):,}")
        print("\nYearly summary:")
        print(yearly_summary(df).to_string(index=False))
        print("\nDistrict summary:")
        print(district_summary(df).to_string(index=False))

if __name__ == "__main__":
    main()
