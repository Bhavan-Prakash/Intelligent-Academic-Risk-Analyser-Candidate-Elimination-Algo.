from connection import connect

def database():

    try:


        conn = connect()

        csr = conn.cursor()

        csr.execute("create database if not exists student_candidate_elimination")

        csr.execute("use student_candidate_elimination")

        csr.execute("""

                        create table if not exists student(
                        attendance varchar(20) not null,
                        assignment varchar(20) not null,
                        internal_marks varchar(20) not null,
                        study_hours varchar(20) not null,
                        participation varchar(20) not null,
                        result varchar(20) not null
                    )

                    """)
        
        csr.execute("""

                        insert into student
                        (attendance,assignment,internal_marks,study_hours,participation,result)
                        values
                        ('high','yes','high','high','active','pass'),
                        ('high','yes','high','medium','active','pass'),
                        ('high','yes','medium','high','active','pass'),
                        ('medium','yes','medium','medium','active','pass'),
                        ('high','yes','medium','medium','active','pass'),
                        ('medium','yes','high','high','active','pass'),
                        ('high','no','high','high','active','pass'),
                        ('medium','yes','medium','high','active','pass'),
                        ('high','yes','low','high','active','pass'),
                        ('medium','yes','high','medium','active','pass'),
                        ('high','yes','high','low','active','pass'),
                        ('medium','yes','medium','low','active','pass'),
                        ('low','yes','medium','medium','active','pass'),
                        ('medium','no','medium','high','active','pass'),
                        ('high','yes','medium','medium','passive','pass'),
                        ('low','no','low','low','passive','fail'),
                        ('low','no','medium','low','passive','fail'),
                        ('low','yes','low','low','passive','fail'),
                        ('medium','no','low','medium','passive','fail'),
                        ('low','no','low','medium','passive','fail'),
                        ('medium','no','medium','low','passive','fail'),
                        ('low','yes','low','medium','passive','fail'),
                        ('low','no','high','low','passive','fail'),
                        ('medium','no','low','low','passive','fail'),
                        ('low','no','medium','medium','passive','fail'),
                        ('medium','yes','low','low','passive','fail'),
                        ('low','yes','medium','low','passive','fail'),
                        ('medium','no','high','low','passive','fail'),
                        ('low','no','low','high','passive','fail'),
                        ('medium','no','medium','medium','passive','fail');

                    """)
        
        csr.commit()

        conn.commit()

        csr.close()
        conn.close()

        print("succesfully ran the database_table_creation file")

    
    except Exception as e:

        print("Error in file database_table.py")