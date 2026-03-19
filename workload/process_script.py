import argparse
import time
import boto3
from pathlib import Path

def main():
    # 1. Listen for the instructions from the Dispatcher
    parser = argparse.ArgumentParser()
    parser.add_argument('--s3-input', required=True, help="The S3 URI of the file to process")
    args = parser.parse_args()
    
    s3_uri = args.s3_input
    print(f"☁️ [WORKER STARTING] Received instructions to process: {s3_uri}")
    
    # We parse the s3:// string into bucket name and file path
    # Example: s3://my-hpc-data-bucket/inputs/data.csv
    uri_without_prefix = s3_uri.replace("s3://", "")
    bucket_name = uri_without_prefix.split("/")[0]
    s3_key = "/".join(uri_without_prefix.split("/")[1:])
    
    s3_client = boto3.client('s3')
    local_file_name = Path(s3_key).name
    
    # --- PHASE 1: PULL ---
    print(f"📥 [PHASE 1] Downloading {local_file_name} from S3...")
    # s3_client.download_file(bucket_name, s3_key, local_file_name)
    
    
    # --- PHASE 2: PROCESS ---
    print(f"⚙️ [PHASE 2] Initializing heavy compute on {local_file_name}...")
    # This is where your actual scientific/math code goes!
    time.sleep(3) # Pretending to do crazy matrix multiplication
    
    # Create a fake results file
    results_file = f"results_{local_file_name}"
    with open(results_file, "w") as f:
        f.write("MATRIX MULTIPLICATION COMPLETE. ALL SYSTEMS NOMINAL.")
    
    print(f"✅ [PHASE 2] Compute complete. Results saved to {results_file}")
    
    
    # --- PHASE 3: PUSH ---
    output_s3_key = f"outputs/{results_file}"
    print(f"📤 [PHASE 3] Uploading results back to S3: s3://{bucket_name}/{output_s3_key}")
    # s3_client.upload_file(results_file, bucket_name, output_s3_key)
    
    print(f"🎉 [WORKER FINISHED] Shutting down container.")

if __name__ == '__main__':
    main()
