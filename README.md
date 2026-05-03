# Flask DevOps Pipeline
### CIS 4930 Cumulative Project

A working CI/CD pipeline that integrates GitHub, Jenkins, Docker, and Flask into one automated workflow.

---

## Tools Used

| Tool    | Role                                      |
|---------|-------------------------------------------|
| GitHub  | Source control and trigger for Jenkins    |
| Jenkins | Automation server running the pipeline    |
| Docker  | Containerization and deployment           |
| Flask   | Python web application                    |

---

## Project Structure

```
flask-devops-project/
├── app/
│   ├── app.py            # Flask application
│   ├── requirements.txt  # Python dependencies
│   └── test_app.py       # Pytest unit tests
├── Dockerfile            # Container image definition
├── docker-compose.yml    # Local run configuration
├── Jenkinsfile           # CI/CD pipeline definition
└── README.md
```

---

## Local Setup (Mac/Linux)

### Prerequisites

- Docker Desktop installed and running
- Python 3.11+ (for local testing only)

### Run with Docker Compose

```bash
git clone https://github.com/ibrokhimkarimjonov/flask-devops-project.git
cd flask-devops-project

docker-compose up --build -d
```

Visit: http://localhost:5000

### Run Tests Locally

```bash
pip install -r app/requirements.txt
cd app
pytest test_app.py -v
```

### Stop the App

```bash
docker-compose down
```

---

## Jenkins Setup

### Prerequisites

- Jenkins installed (local or server)
- Docker available to the Jenkins agent
- GitHub repository created and code pushed

### Step 1: Create a Pipeline Job

1. Open Jenkins at http://localhost:8080
2. Click **New Item**
3. Name it `flask-devops-pipeline`
4. Select **Pipeline** and click OK

### Step 2: Configure the Pipeline

1. Under **Pipeline**, set Definition to **Pipeline script from SCM**
2. Set SCM to **Git**
3. Enter your GitHub repository URL
4. Set Branch to `*/main`
5. Set Script Path to `Jenkinsfile`
6. Click **Save**

### Step 3: Run the Pipeline

Click **Build Now**. The pipeline will:
1. Pull the latest code from GitHub
2. Build the Docker image
3. Run all unit tests
4. Deploy the container
5. Verify the app is healthy

---

## API Endpoints

| Endpoint  | Description                        |
|-----------|------------------------------------|
| `/`       | Returns status message and time    |
| `/health` | Health check (returns 200 OK)      |
| `/info`   | Lists tools and environment info   |

---

## Testing the Running App

```bash
# Home endpoint
curl http://localhost:5000/

# Health check
curl http://localhost:5000/health

# App info
curl http://localhost:5000/info
```

### Expected Output (health endpoint)

```json
{
  "service": "flask-devops-app",
  "status": "healthy",
  "version": "1.0.0"
}
```
