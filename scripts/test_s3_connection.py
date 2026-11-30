
import os

import boto3
from dotenv import load_dotenv
from botocore.exceptions import BotoCoreError, ClientError

load_dotenv()

bucket_name = "resolveiq-k8s-docs-814404478251-ap-southeast-2-an"
region = os.getenv("AWS_DEFAULT_REGION")

if not region:
    raise RuntimeError("AWS_DEFAULT_REGION is missing from .env")

try:
    s3 = boto3.client("s3", region_name=region)

    response = s3.list_objects_v2(
        Bucket=bucket_name,
        MaxKeys=5,
    )

    print("AWS authentication successful.")
    print(f"Bucket: {bucket_name}")
    print(f"Region: {region}")
    print(f"Objects currently in bucket: {response.get('KeyCount', 0)}")

except (BotoCoreError, ClientError) as exc:
    print(f"S3 connection failed: {exc}")
    raise
