from connection import connect
import pandas as pd

class algo():

    def __init__(self):
        self.conn = connect()

    def get_data(self):
        query = "select * from student_candidate_elimination.student"
        self.df = pd.read_sql(query, self.conn)

    def main_logic(self):
        features = self.df.iloc[:,:-1].values
        target = self.df.iloc[:,-1].values

        s = features[0].copy

        g = [["?" for _ in range(len(s))]for _ in range(len(s))]

        for i in range(len(s)):
            for j in range(len(s)):
                    if target == "pass":
                        if self.df[i][j] != s[i]:
                            s[i] = "?"
                    else:
                        if self.df[i][j] != s[i]:
                              g[j][j] = s[i]
                        elif self.df[i][j] == s[i]:
                             g[j][j] = "?"

        
                             






