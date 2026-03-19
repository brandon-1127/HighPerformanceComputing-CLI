variable "bucket_name" {
  description = "The globally unique name for the S3 data bucket"
  type        = string
  # No default! force name
}

variable "queue_name" {
  description = "The name of the AWS Batch job queue"
  type        = string
  default     = "hpc-production-queue"
}

variable "max_cpus" {
  description = "The maximum number of CPUs the cluster is allowed to turn on"
  type        = number
  default     = 64
}
