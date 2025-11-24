# Imports the Google Cloud client library
from google.cloud import storage
from decouple import config
import time
import random

storage_client = storage.Client()

bucket_name = config('BUCKET_NAME')

def generate_random_file_name():
    random_number = random.randint(100000, 999999)
    name = f"{int(time.time())}-{random_number}.zip"
    return name


def upload_to_gcs(file_path):
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    file_name = generate_random_file_name()
    blob_name = f"builds/{file_name}"
    blob = bucket.blob(blob_name)
    blob.upload_from_filename(file_path)
    gcs_source = f"gs://{bucket_name}/{blob_name}"
    print(f"Uploaded source to {gcs_source}")
    return gcs_source


