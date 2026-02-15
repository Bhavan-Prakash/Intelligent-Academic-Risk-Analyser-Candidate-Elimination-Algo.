from connection import connect
import pandas as pd

class algo():

    def __init__(self):
        self.conn = connect()

    def get_data(self):
        query = "select * from student_candidate_elimination.student"
        self.df = pd.read_sql(query, self.conn)

    def main_logic(self):
        