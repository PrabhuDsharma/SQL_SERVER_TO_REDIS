from sys import exception

import boto3
import os
from dotenv import load_dotenv

load_dotenv()

def upload_to_S3(file_path, bucket_name,s3_key):

    if not os.path.exists(file_path):
        print("file not found: {file_path}")
        return
    s3_client = boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_KEY_ID"),
        region_name=os.getenv("AWS_REGION"),
    )

    try:
        s3_client.upload_file(
            file_path,
            bucket_name,
            s3_key
        )
        print(f"File Uploaded Succesfully: {s3_key}")

    except exception as e:
        print("Error: {e}")    

if __name__ == "__main__":
 
 upload_to_S3(
        file_path="data/Sales_Customers_2026-06-18.csv",
        bucket_name=os.getenv("S3_BUCKET_NAME"),
        s3_key="prabhu_folder/Sales_Customers_2026-06-18.csv"
    )
 
 

