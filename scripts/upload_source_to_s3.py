
import hashlib
import os
from pathlib import Path

import boto3
from dotenv import load_dotenv
from botocore.exceptions import ClientError

load_dotenv()

BUCKET_NAME = "resolveiq-k8s-docs-814404478251-ap-southeast-2-an"
REGION = os.getenv("AWS_DEFAULT_REGION")

SOURCE_FILE = Path(
    "data/source_documents/kubernetes/v1.25/deprecation-guide.md"
)

SOURCE_URL = (
    "https://raw.githubusercontent.com/kubernetes/website/"
    "release-1.25/content/en/docs/reference/using-api/"
    "deprecation-guide.md"
)


def main() -> None:
    if not REGION:
        raise RuntimeError("AWS_DEFAULT_REGION is missing from .env")

    if not SOURCE_FILE.is_file():
        raise FileNotFoundError(f"Source file not found: {SOURCE_FILE}")

    document_bytes = SOURCE_FILE.read_bytes()
    sha256 = hashlib.sha256(document_bytes).hexdigest()

    object_key = (
        f"kubernetes/v1.25/deprecation-guide/sha256-{sha256}.md"
    )

    s3 = boto3.client("s3", region_name=REGION)

    # Avoid uploading the same content again.
    try:
        existing = s3.head_object(
            Bucket=BUCKET_NAME,
            Key=object_key,
        )

        if existing.get("Metadata", {}).get("sha256") != sha256:
            raise RuntimeError("Existing S3 object has unexpected metadata.")

        print("Matching object already exists. Skipping upload.")

    except ClientError as exc:
        error_code = exc.response.get("Error", {}).get("Code")

        if error_code not in ("404", "NoSuchKey", "NotFound"):
            raise

        response = s3.put_object(
            Bucket=BUCKET_NAME,
            Key=object_key,
            Body=document_bytes,
            ContentType="text/markdown",
            Metadata={
                "sha256": sha256,
                "source": SOURCE_URL,
                "kubernetes-version": "1.25",
            },
        )

        print("Upload successful.")
        print(f"S3 Version ID: {response.get('VersionId')}")

    # Download the uploaded object and verify its contents.
    downloaded = s3.get_object(
        Bucket=BUCKET_NAME,
        Key=object_key,
    )

    try:
        downloaded_bytes = downloaded["Body"].read()
    finally:
        downloaded["Body"].close()

    downloaded_sha256 = hashlib.sha256(downloaded_bytes).hexdigest()

    if downloaded_sha256 != sha256:
        raise RuntimeError("Checksum mismatch: S3 verification failed.")

    print("\nS3 verification successful.")
    print(f"Bucket: {BUCKET_NAME}")
    print(f"Object key: {object_key}")
    print(f"Original SHA-256: {sha256}")
    print(f"Downloaded SHA-256: {downloaded_sha256}")
    print(f"File size: {len(downloaded_bytes)} bytes")


if __name__ == "__main__":
    main()
