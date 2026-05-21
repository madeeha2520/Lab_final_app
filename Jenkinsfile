pipeline {
    agent any

    environment {
        IMAGE_NAME = "flask-user-app"
        DOCKER_USER = credentials('dockerhub-credentials')
        KUBECONFIG = "/var/lib/jenkins/.kube/config"
    }

    stages {
        stage('Code Fetch') {
            steps {
                git branch: 'main',
                    credentialsId: 'github-credentials',
                    url: 'https://github.com/your-username/Lab_final_app.git'
            }
        }

        stage('Docker Build & Push') {
            steps {
                script {
                    sh """
                        echo "${DOCKER_USER_PSW}" | docker login -u "${DOCKER_USER_USR}" --password-stdin
                        docker build -t ${DOCKER_USER_USR}/${IMAGE_NAME}:${BUILD_NUMBER} .
                        docker push ${DOCKER_USER_USR}/${IMAGE_NAME}:${BUILD_NUMBER}
                        docker tag ${DOCKER_USER_USR}/${IMAGE_NAME}:${BUILD_NUMBER} ${DOCKER_USER_USR}/${IMAGE_NAME}:latest
                        docker push ${DOCKER_USER_USR}/${IMAGE_NAME}:latest
                    """
                }
            }
        }

        stage('Kubernetes Deployment') {
            steps {
                sh """
                    kubectl apply -f k8s/pvc.yaml --validate=false
                    kubectl apply -f k8s/deployment.yaml --validate=false
                    kubectl apply -f k8s/service.yaml --validate=false
                """
            }
        }

        stage('Monitoring (Prometheus & Grafana)') {
            steps {
                echo 'Applying Prometheus + Grafana YAML'
                sh 'kubectl apply -f monitoring/monitoring-all.yaml'
                sh 'kubectl get pods -n monitoring'
                sh 'kubectl get svc -n monitoring'
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline executed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check logs!'
        }
    }
}
