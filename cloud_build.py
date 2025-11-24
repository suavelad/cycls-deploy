import google.auth
from google.cloud.devtools import cloudbuild_v1
from decouple import config
from google.cloud import run_v2

project_id = config('PROJECT_ID')
region = "us-central1"



def run_cloudbuild(gcs_source_uri, service_name):
    """
    Starts a Cloud Build job to build and deploy a service to Cloud Run.

    
    gcs_source_uri (str): The gs:// URI of the source code zip file in GCS.
    service_name (str): The name of the Cloud Run service.
    
    """

    client = cloudbuild_v1.services.cloud_build.CloudBuildClient()

    build = cloudbuild_v1.Build()

    # The source of the build is the GCS object.
    build.source = {"storage_source": {"bucket": config('BUCKET_NAME'), "object": gcs_source_uri.split(f"gs://{config('BUCKET_NAME')}/")[1]}}

    image_name = f"gcr.io/{project_id}/{service_name}"

    
    build.steps = [
        # Build the container image
        {
            "name": "gcr.io/cloud-builders/docker",
            "args": ["build", "-t", image_name, "."],
        },
        # Push the container image to Container Registry
        {"name": "gcr.io/cloud-builders/docker", "args": ["push", image_name]},
        
        # Deploy container image to Cloud Run
        {
            "name": "gcr.io/google.com/cloudsdktool/cloud-sdk",
            "entrypoint": "gcloud",
            "args": ["run", "deploy", service_name, "--image", image_name, "--region", region, "--platform", "managed", "--allow-unauthenticated"],
        },
    ]

    operation = client.create_build(project_id=project_id, build=build)

    print(f"Metadata: {operation.metadata}")

    result = operation.result()
    
    print(f"Result: {result.status}")
    return result


def get_cloud_run_url(service_name):

    client = run_v2.ServicesClient()
    service_path = client.service_path(project_id, region, service_name)
    service = client.get_service(name=service_path)
    return service.uri
