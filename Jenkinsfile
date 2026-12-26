
pipeline {

    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout Code') {
            steps {
                echo 'Downloading Selenium project from GitHub'
                checkout scm
            }
        }


stage('Setup Python') {
    steps {
        echo 'Removing old virtual environment'

        bat 'if exist venv rmdir /s /q venv'

        echo 'Creating fresh virtual environment'

        bat 'python -m venv venv'

        echo 'Checking pip version'

        bat 'venv\\Scripts\\python.exe -m pip --version'

        echo 'Installing project dependencies'

        bat 'venv\\Scripts\\python.exe -m pip install -r requirements.txt'
    }
}



        stage('Run Selenium Tests') {
            steps {
                echo 'Executing Pytest test cases'

                bat 'if not exist reports mkdir reports'

                bat 'venv\\Scripts\\python.exe -m pytest -v --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml'
            }
        }

        stage('Test Results') {
            steps {
                junit allowEmptyResults: true,
                      testResults: 'reports/junit.xml'

                archiveArtifacts artifacts: 'reports/**',
                                 allowEmptyArchive: true
            }
        }
    }

    post {
        always {
            echo 'Pipeline execution completed'
        }

        success {
            echo 'All pipeline stages completed successfully'
        }

        failure {
            echo 'Pipeline execution failed'
        }
    }
}
