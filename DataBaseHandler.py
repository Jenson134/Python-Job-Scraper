import os
import sys
import sqlite3

class DataBaseHandler():
    def __init__(self):
        self.DB_NAME = 'jobs.db'
        self.db = None
        self.cursor = None

    def connect_db(self):
        """
        CREATE or initialize connection to database
        """

        if self.db_exists(self.DB_NAME) != True:
            try:
                self.db = sqlite3.connect(self.DB_NAME)
                self.cursor = self.db.cursor()
                print('Creating table...')
                self.cursor.execute("CREATE TABLE jobs ("
                            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                            "job_title varchar(250) NOT NULL, "
                            "company_name varchar(250) NOT NULL, "
                            "location varchar(250) NOT NULL, "
                            "date_posted varchar(250) NOT NULL, "
                            "tags varchar(250) NOT NULL);"               
                            )
                
                self.db.commit()
                print('Table created!')
            except Exception as e:
                print(f"Error ocurred, could not create table: {e}")
                sys.exit(0)                
        else:
            self.db = sqlite3.connect(self.DB_NAME)
            self.cursor = self.db.cursor()
            print(f"Database '{self.DB_NAME}' was found!")


    def db_exists(self, filename):
        try:
            cwd = os.getcwd()

            filepath = os.path.join(cwd, filename)

            return os.path.isfile(filepath)
        except Exception as e:
            print(f"Error loading databases: {e}")
            return False
        
    def insert_scraped_data(self, data: dict):
        """
        Freshly scraped data inputted into database
        Redundant entries are avoided.
        """

        additions = 0
        for key in data.keys():
            job_title = data[key][0]
            company_name = data[key][1]
            location = data[key][2]
            date_posted = data[key][3]
            tags = data[key][4]

            self.cursor.execute(
                "SELECT * FROM jobs WHERE "
                "job_title = ? AND "
                "company_name = ? AND " 
                "date_posted = ?;",
                (job_title, company_name, date_posted)
                )
            
            rows = self.cursor.fetchall()

            if rows == []:
                additions += 1
                self.cursor.execute(
                    "INSERT INTO jobs (job_title, company_name, location, date_posted, tags) "
                    "VALUES(?, ?, ?, ?, ?);", 
                    (job_title, company_name, location, date_posted, tags)
                )

        if additions >= 1:
            self.db.commit()
            return print(f"Additions: {additions} records inserted succesfully")
        else:
            return print("Nothing to insert")


            
