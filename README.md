# Piazza API: Advanced Cloud Computing Coursework

## Project goal 

Piazza is a discussion platform where registered users publish posts by topic, react and comment. Expired posts remain readable but accept no further interactions.

The main technologies used are:

- Python and FastAPI to create the API.
- Pydantic for validation of user input.
- SQLAlchemy to create and work with databases and SQLite for data storage of user information.
- JWT bearer authentication for user authentication.
- pytest and FastAPI TestClient for automated testing.
- Docker and Docker Hub for containerisation.
- Google Cloud Engine for VM deployment and Kubernetes for deployment.

## Requirements

- Python 3.10 or later
- pip
- Python editor, VS Code was used for this project

For deployment:

- Docker Engine.
- A Docker Hub account.
-  A Google Cloud project with billing enabled.
- Access to a Google Cloud Compute Engine VM.
- GKE and Google Cloud Shell for Kubernetes deployment.

## Installation

Create a virtual environment:

> python -m venv .venv

Activate it on Windows PowerShell:

> .venv\Scripts\Activate.ps1

Or on macOS/Linux:

> source .venv/bin/activate

Install the dependencies:

> python -m pip install -r requirements.txt

Before starting the app a JWT_SECRET variable is needed for signing authenitcation tokens:

Generate a secret using:

> python -c "import secrets; print(secrets.token_hex(32))"

Copy the result into an environment variable in the terminal where you run Uvicorn.

On macOS/Linux:

> export JWT_SECRET="paste-your-generated-value-here"

On Windows PowerShell:

> $env:JWT_SECRET = "paste-your-generated-value-here"

Start the application:

> uvicorn main:app --reload

Testing

Open the API documentation at:

http://127.0.0.1:8000/docs

The page above will allow you to test application features manually, pytest automated tests have been included.

API endpoints

# API endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Log in and get an access token |
| POST | `/posts` | Create a post |
| GET | `/posts` | View posts and filter by topic or status |
| GET | `/posts/{post_id}` | View a specific post |
| PUT | `/posts/{post_id}/reaction` | Like or dislike a post |
| POST | `/posts/{post_id}/comments` | Add a comment |
| GET | `/health` | Check that the API is running |

GET /topics/{topic}/most-active endpoint has not been implemented and is a known limitation.

Users must log in and provide a valid bearer token when accessing the post endpoints.

## Automated tests

pytest and FastAPI's TestClient are used for automated testing.

Tests use a temporary SQLite database to not affect the orginal database.

Run test from project root using:

> python -m pytest -v

Tests are located in a test folder.

## Docker and Google Cloud VM

The Dockerfile installs the Python dependencies and runs the API using Uvicorn.

Build the image:


> docker build -t piazza-api:v1 .


Create a private `.env` file using the following settings:


> DATABASE_URL=sqlite:////data/piazza.db

> JWT_SECRET=YOUR_GENERATED_SECRET


Create the volume:


> docker volume create piazza-data


Run the application on the Google Cloud VM:


>docker run -d \
  --name piazza-api \
  -p 80:8000 \
  --env-file .env \
  --mount type=volume,source=piazza-data,target=/data \
  piazza-api:v1


Check that it is working:


> docker ps
docker logs piazza-api
curl -i http://127.0.0.1/health


The API can then be accessed through the VM's external IP address:


> http://VM_EXTERNAL_IP/docs


To test persistence, create a post and record its ID, then remove the container:


> docker rm -f piazza-api


Run the same docker run command again, using the existing piazza-data volume, and retrieve the original post.

### Docker Hub

The image is published using a version tag.

Image: 

> YOUR_DOCKERHUB_USERNAME/piazza-api:v1

To tag and push it:


>docker login --username YOUR_DOCKERHUB_USERNAME

> docker tag piazza-api:v1 YOUR_DOCKERHUB_USERNAME/piazza-api:v1

> docker push YOUR_DOCKERHUB_USERNAME/piazza-api:v1


To pull the image:

> docker pull YOUR_DOCKERHUB_USERNAME/piazza-api:v1

## Kubernetes (GKE)

The next deployment stage uses Google Kubernetes Engine.

For Piazza, the assignment requires one replica, a `Recreate` Deployment, a `LoadBalancer` Service and a PersistentVolumeClaim for the SQLite database. The database URL is supplied through a ConfigMap, while the JWT secret is stored as a Kubernetes Secret.

The Kubernetes manifests are kept in the `k8s` folder.

Once connected to the GKE cluster, create the JWT Secret securely and apply the configuration:


> kubectl apply -f k8s/configmap.yaml
> kubectl apply -f k8s/pvc.yaml
> kubectl apply -f k8s/deployment.yaml
> kubectl apply -f k8s/service.yaml


Check the deployment:


> kubectl get deployments,pods,services,pvc

The deployment needs to be tested by creating a post through the external API, deleting the application Pod and checking that the replacement Pod can still retrieve the post.

A second image version (`v2`) must also be deployed and tested without losing the saved data.

After collecting evidence, the application resources can be removed:


> kubectl delete -f k8s/service.yaml
> kubectl delete -f k8s/deployment.yaml
> kubectl delete -f k8s/pvc.yaml
> kubectl delete -f k8s/configmap.yaml
> kubectl delete secret piazza-secrets

The GKE cluster should also be deleted in Google Cloud Console.
