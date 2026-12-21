pipeline {
  agent any
  environments{
    python='C:/Users/STUDENT/AppData/Local/Programs/Python/Python313/python.exe'

  }
  stages {
     stage('Checkout:') {
          steps{
            checkout scm
         }
      }
stage('Building') {
     steps{
        echo 'building'
        bat 'python -m py_comppile python.py'
    }
}
stage('Testing'){
      steps{
        echo 'starting tests'
        bat 'python -m unittest python'
    }
}
stage('Run'){
      steps{
        bat 'python python.py'
    }
  }
}
post{
  success{
        echo 'CI Pipeline completed successfully'
      }
 failure{
       echo 'CI Pipeline failed'
}
}
}
