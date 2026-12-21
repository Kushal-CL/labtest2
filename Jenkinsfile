pipeline {
    agent any

    environment {
       PYTHON = 'C:/Users/STUDENT/AppData/Local/Programs/Python/Python313/python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Building') {
            steps {
                echo 'building'
                bat '"%PYTHON%" -m py_compile app.py'
            }
        }
        stage('Testing') {
            steps {
                echo 'starting testing'
                bat '"%PYTHON%" -m py_compile app.py'
                echo 'Test completed'
    }
}
        stage('Running') {
            steps {
                echo 'running the program'
                bat '"%PYTHON%" app.py'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline success'
        }
        failure {
            echo 'CI Pipeline failed'
        }
    }
}
