from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data


def run_etl():
    raw = extract_data()
    processed = transform_data()
    load_data(processed)


if __name__ == "__main__":
    run_etl()
