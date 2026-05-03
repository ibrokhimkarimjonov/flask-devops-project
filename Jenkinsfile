pipeline {
    agent any

    environment {
        IMAGE_NAME = "flask-devops-app"
        CONTAINER_NAME = "flask-devops-app"
        APP_PORT = "5000"
        PATH = "/Applications/Docker.app/Contents/Resources/bin:${env.PATH}"
    }

    stages {

        stage("Checkout") {
            steps {
                echo "Cloning repository from GitHub..."
                checkout scm
                echo "Checkout complete. Workspace contents:"
                sh "ls -la"
            }
        }

        stage("Build") {
            steps {
                echo "Building Docker image: ${IMAGE_NAME}..."
                sh "/usr/local/bin/docker build -t ${IMAGE_NAME}:latest ."
                echo "Docker image built successfully."
                sh "/usr/local/bin/docker images ${IMAGE_NAME}"
            }
        }

        stage("Verify") {
            steps {
                echo "Running unit tests inside a temporary container..."
                sh """
                    /usr/local/bin/docker run --rm \
                        --name flask-test-runner \
                        ${IMAGE_NAME}:latest \
                        python -m pytest test_app.py -v
                """
                echo "All tests passed."
            }
        }

        stage("Deploy") {
            steps {
                echo "Stopping and removing any existing container..."
                sh "/usr/local/bin/docker rm -f ${CONTAINER_NAME} || true"

                echo "Starting new container on port ${APP_PORT}..."
                sh """
                    /usr/local/bin/docker run -d \
                        --name ${CONTAINER_NAME} \
                        -p ${APP_PORT}:5000 \
                        --restart unless-stopped \
                        ${IMAGE_NAME}:latest
                """
                echo "Container started successfully."
                sh "/usr/local/bin/docker ps --filter name=${CONTAINER_NAME}"
            }
        }

        stage("Health Check") {
            steps {
                echo "Waiting for application to become ready..."
                sh "sleep 5"

                echo "Running health check against /health endpoint..."
                sh """
                    STATUS=\$(curl -s -o /dev/null -w "%{http_code}" http://localhost:${APP_PORT}/health)
                    if [ "\$STATUS" = "200" ]; then
                        echo "Health check passed. HTTP status: \$STATUS"
                    else
                        echo "Health check FAILED. HTTP status: \$STATUS"
                        exit 1
                    fi
                """

                echo "Fetching application response:"
                sh "curl -s http://localhost:${APP_PORT}/health | python3 -m json.tool"
            }
        }
    }

    post {
        success {
            echo "Pipeline completed successfully. Application is live at http://localhost:${APP_PORT}"
        }
        failure {
            echo "Pipeline failed. Cleaning up container if it exists..."
            sh "/usr/local/bin/docker rm -f ${CONTAINER_NAME} || true"
        }
    }
}
