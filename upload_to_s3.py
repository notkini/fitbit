import boto3
from pathlib import Path

BUCKET_NAME = "kini-fitbit-health-data"  # your actual bucket name
S3_PREFIX = "fitbit-health/processed/"


PROCESSED_DIR = Path("data/processed")

def main():
    s3 = boto3.client("s3")

    for path in PROCESSED_DIR.glob("summary_*.json"):
        key = S3_PREFIX + path.name
        s3.upload_file(str(path), BUCKET_NAME, key)
        print(f"Uploaded {path} -> s3://{BUCKET_NAME}/{key}")

if __name__ == "__main__":
    main()
