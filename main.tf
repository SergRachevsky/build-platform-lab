provider "aws" {
  region              = "eu-central-1"
  allowed_account_ids = ["257913379343"]
}

resource "aws_s3_bucket" "lab_01" {
  bucket = "sr-lab-bucket-01"
  tags = {
    Name = "sr Lab first bucket"
  }
}