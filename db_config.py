import mysql.connector


def get_database_connection():
     connection = mysql.connector.connect(
         host = 'gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
         user = 'di1ywv2uH3E8Y8y.root',
         password = 'N0jFMKvY6HyYBfwr',
         port='4000',
         database = 'student_task_manager_2'
     )
     return connection