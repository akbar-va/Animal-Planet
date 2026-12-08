
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/akbar-va/Animal-Planet.git'
            }
        }

        stage('Install Dependencies') {
    steps {
        bat '''
            "C:\\Users\\DEVOPS\\AppData\\Local\\Python\\bin\\python.exe" --version

            "C:\\Users\\DEVOPS\\AppData\\Local\\Python\\bin\\python.exe" -m venv venv

            venv\\Scripts\\python -m pip install -r requirements.txt

            venv\\Scripts\\python -m pip install pytest
        '''
    }
}

        stage('Run Tests') {
            steps {
                bat '''
                    venv\\Scripts\\python -m pytest -v
                '''
            }
        }

        stage('Build Verification') {
            steps {
                bat '''
                    venv\\Scripts\\python -m py_compile app.py
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask application pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}
