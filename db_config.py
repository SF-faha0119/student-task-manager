import mysql.connector

# function for Database connection
def get_database_connection():

        # Database connection Details 
        connection = mysql.connector.connect(

             host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
             user = "2NXffApXAKg14hY.root",
             password ="Zfma894gF6UtuEGT",
             database = "student_task_manager",
             port = 4000

        )
        return connection

