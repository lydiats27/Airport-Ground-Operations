import boto3
import os

BUCKET = "airport-ground-operations-data"
PREFIX = "raw/streamed_events/"
LOCAL_DIR = "data/raw"

os.makedirs(LOCAL_DIR, exist_ok=True)

s3 = boto3.client("s3", region_name="ap-south-2")

paginator = s3.get_paginator("list_objects_v2")

downloaded = 0
skipped = 0

print("Checking S3 for new airport events...")

for page in paginator.paginate(Bucket=BUCKET, Prefix=PREFIX):

    for obj in page.get("Contents", []):

        key = obj["Key"]

        if not key.endswith(".json"):
            continue

        filename = os.path.basename(key)
        local_path = os.path.join(LOCAL_DIR, filename)

        if not os.path.exists(local_path):

            s3.download_file(BUCKET, key, local_path)
            downloaded += 1

        else:
            skipped += 1

print("\n========== S3 SYNC COMPLETE ==========")
print("New files downloaded:", downloaded)
print("Existing files skipped:", skipped)
print("Local JSON files:", len(os.listdir(LOCAL_DIR)))