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

    def insert_med(self, medicine_name, price, manufacture, category, discount, photo):
        with self.cursor() as cur:
            print('db', photo)
            cur.execute("insert into medicines(medicine_name, price, manufacturer, category, discount, image) VALUES (%s, %s, %s, %s, %s, %s)",
                        (medicine_name, price, manufacture, category, discount, photo))
        self.conn.commit()

    def edit_medicine(self, medicine_id, medicine_name, price, manufacture, category, discount, photo):
        with self.cursor() as cur:
            cur.execute("update medicines set medicine_name = %s, price = %s, manufacturer = %s, category = %s, discount = %s, image = %s WHERE medicine_id = %s",
                        (medicine_name, price, manufacture, category, discount, photo, medicine_id))
        self.conn.commit()
    def del_medicine(self, medicine_id):
        with self.cursor() as cur:
            cur.execute("delete from medicines WHERE medicine_id = %s",
                        medicine_id)
        self.conn.commit()


dao = Database()



