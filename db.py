import pymysql
from pymysql.cursors import DictCursor


class Database:
    def __init__(self):
        self.conn = pymysql.connect(
            host = 'localhost',
            port = 3307,
            user = 'root',
            password = 'root',
            database = 'medicine',
            cursorclass = DictCursor
        )
    def cursor(self):
        return self.conn.cursor()

    def login(self, login, password):
        with self.cursor() as cur:
            cur.execute("select * from users where username = %s and password = %s", (login, password))
            return cur.fetchone()

    def get_all_medicines(self):
        with self.cursor() as cur:
            cur.execute("select * from medicines")
            return cur.fetchall()

    def


dao = Database()



