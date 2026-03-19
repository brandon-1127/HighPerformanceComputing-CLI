import boto3
from pathlib import Path
from aws_dispatcher import s3_manager

def dispatch_to_aws(files, job_queue="my-hpc-queue",job_definition="my-hpc-job-def"):
    print("Starting AWS dispatcher")

    # 1. initialize aws batch client (control for batch)
    batch_client = boto3.client('batch', region_name='us-east-1')

    for file in files:
        path = Path(file_str)
        job_name=f"ProcessJob_{path.stem}"

        #upload local file to s3 first
        s3_uri = upload_to_s3(file_str)
        if not s3_uri:
            continue

        print(f"prep to send {job_name} to cloud")

        #2. JSON payload + submit the job, pass s3 uri instead of local file
        try:
            print(f"transmitting to AWS batch queue: {job_queue}")
            response = batch_client.submit_job(
                jobName = job_name,
                jobQueue = job_queue,
                jobDefinition = job_definition,

                #telling s3 where to find the file 
                containerOverrides={
                    'command':['python3','process_script.py','--s3-input',s3_uri]
                }
            )

            job_id = response['jobId']
            print(f"submitted, id:  {job_id}")

        except Exception as e:
            print(f"Error submitting job {job_name}: {e}")

    print("dispatch complete")