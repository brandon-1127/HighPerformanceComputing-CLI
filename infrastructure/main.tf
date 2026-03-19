#1. tell terraform use aws
provider "aws" {
    region = "us-east-1"
}

#2. data warehosue, s3 bucket
#define bucket
resource "aws_s3_bucket" "hpc_data"{
    bucket = var.bucket_name
}

#3. aws batch compute environment
#defines the parameters for our ec2 servers
resource "aws_batch_compute_environment" "hpc_cluster"{
    compute_environment_name = "hpc-worker-nodes"
    compute_resources{
        type = "EC2"
        min_vcpus = 0
        max_vcpus = var.max_cpus
        instance_types = ["optimal"]

        #netowrking and security groups also
    }
    type="MANAGED"
}

#4. aws batch job queue
#job sits here until servers are ready/empty
resource "aws_batch_job_queue" "hpc_queue"{
    name = var.queue_name
    state = "ENABLED"
    priority = 1
    compute_environments = [aws_batch_compute_environment.hpc_cluster.arn]
}

#5.job definition
# points aws batch to the docker container
resource "aws_batch_job_definition" "hpc_job"{
    name = "my-hpc-job-def"
    type = "container"

    # this tell how to run our docker container
    container_properties = <<CONTAINER_PROPS
{
    "image": "my-dockerhub-username/hpc-worker:latest",
    "vcpus": 2,
    "memory": 4096,
    "command": ["python3", "/app/process_script.py"]
}
CONTAINER_PROPS
}