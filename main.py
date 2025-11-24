import argparse
from gcs import upload_to_gcs
from cloud_build import run_cloudbuild, get_cloud_run_url

def run(file_path, service_name):
   
    print(f"Starting deployment for service '{service_name}' with file '{file_path}'...")
    gcs_uri = upload_to_gcs(file_path)
    result = run_cloudbuild(gcs_uri, service_name)
    
    if "SUCCESS" in str(result.status).upper():
        service_url = get_cloud_run_url(service_name)

        print(f"Service '{service_name}' deployed successfully.")

        print(f"Cloud Run URL: {service_url}")
    
    print("\nDeployment process finished.....")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='To deploy a zipped source file to Cloud Run.')
    parser.add_argument('file_path', help='The path to the local zip file.')
    parser.add_argument('service_name', help='The name of the Cloud Run service.')
    args = parser.parse_args()
    run(args.file_path, args.service_name)
