import boto3
from pathlib import Path

def upload_to_s3(file_path_string, bucket_name="my-hpc-data-bucket"):
    s3_client = boto3.client('s3')

    path = Path(file_path_string)

    if not path.exists():
        print(f"file not found:{path.name}")
        return None
    
    s3_key = f"inputs/{path.name}"

    print(f"uploading {path.name} tp s3:{bucket_name}/{s3_key}")

    # We would uncomment this when we have real credentials
    # s3_client.upload_file(str(path), bucket_name, s3_key)
    
    return f"s3://{bucket_name}/{s3_key}"