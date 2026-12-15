pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting source code from GitHub'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image'
                bat 'docker build -t ecommerce-app:%BUILD_NUMBER% -t ecommerce-app:latest .'
            }
        }

        stage('Deploy Container') {
            steps {
                echo 'Deploying E-Commerce Website'

                bat 'docker rm -f ecommerce || exit /b 0'

                bat 'docker run -d -p 8081:80 --name ecommerce ecommerce-app:latest'
            }
        }

        stage('Test Website') {
            steps {
                echo 'Testing E-Commerce Website'

                bat 'powershell -NoProfile -Command "Invoke-WebRequest http://localhost:8081 -UseBasicParsing | Select-Object -ExpandProperty StatusCode"'
            }
        }
    }

    post {
        success {
            echo 'E-Commerce CI/CD Pipeline Completed Successfully!'
        }

        failure {
            echo 'E-Commerce CI/CD Pipeline Failed!'
        }
    }
}