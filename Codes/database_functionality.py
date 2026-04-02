import mysql.connector
from datetime import datetime

class studentDB:
    def __init__(self, host="localhost", user="root", password="Admin7017@", database="student_management"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.conn = None
        self.cursor = None
        self.connect()

    def connect(self):
        self.conn = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )
        self.cursor = self.conn.cursor()
        # Create table if it doesn't exist
        query = """
        CREATE TABLE IF NOT EXISTS student(
            Id INT PRIMARY KEY AUTO_INCREMENT,
            Name VARCHAR(50),
            Gender VARCHAR(10),
            DOB DATE,
            Mobile VARCHAR(15),
            Email VARCHAR(50),
            Address VARCHAR(100),
            Created_Date DATE,
            Created_Time TIME
        )
        """
        self.cursor.execute(query)
        self.conn.commit()

    def add_student(self, name, gender, dob, mobile, email, address):
        try:
            now = datetime.now()
            query = """
            INSERT INTO student (Name, Gender, DOB, Mobile, Email, Address, Created_Date, Created_Time)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(
                query, (name, gender, dob, mobile, email, address, now.date(), now.time()))
            self.conn.commit()
            return True
        except Exception as e:
            return str(e)  # Return error message

    def search_student(self, id, name, gender, dob, mobile, email, address):
        try:
            query = """
            SELECT * FROM student
            WHERE Id LIKE %s
               OR Name LIKE %s
               OR Gender LIKE %s
               OR DOB LIKE %s
               OR Mobile LIKE %s
               OR Email LIKE %s
               OR Address LIKE %s
        """
            self.cursor.execute(
                query, (id, name, gender, dob, mobile, email, address))
            result = self.cursor.fetchall()
            return result

        except Exception as e:
            return str(e)

    def delete_student(self, id):
        try:
            query = 'DELETE FROM student WHERE Id = %s'
            self.cursor.execute(query, (id,))
            self.conn.commit()
            return True
        except Exception as e:
            return str(e)

    def show_all_students(self):
        try:
            query = "SELECT * FROM student"
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except Exception as e:
            return str(e)

    def update_student(self, student_id, name, gender, dob, mobile, email, address):
        try:
            query = """
            UPDATE student
            SET Name=%s, Gender=%s, DOB=%s, Mobile=%s, Email=%s, Address=%s
            WHERE Id=%s
            """
            self.cursor.execute(
                query, (name, gender, dob, mobile, email, address, student_id))
            self.conn.commit()
            return True
        except Exception as e:
            return str(e)

    def show(self):
        """Fetch all student records from the database."""
        try:
            query = "SELECT * FROM student ORDER BY Id ASC"
            self.cursor.execute(query)
            result = self.cursor.fetchall()
            return result
        except Exception as e:
            return str(e)