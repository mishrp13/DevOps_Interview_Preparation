```


pipeline {
    agent {
        label 'stapp01'
    }
    
    stages {
        stage('Deploy') {
            steps {
                sh "git clone https://3000-port-ybm5tjkqgadvfd4b.labs.kodekloud.com/sarah/web_app.git /tmp/app"
                
                sh "cp -r /tmp/app/* /var/www/html/"
            }
        }
    }
}

