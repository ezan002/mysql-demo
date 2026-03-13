import pymysql


class MySqlHelper:

    def __init__(self, host, user, password, database, port=3306):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port

    def get_conn(self):
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
            port=self.port,
            charset="utf8mb4"
        )

    def execute(self, sql, params=None):

        conn = self.get_conn()
        cursor = conn.cursor()

        try:

            rows = cursor.execute(sql, params)

            conn.commit()

            return rows

        except Exception as e:

            conn.rollback()

            raise e

        finally:

            cursor.close()
            conn.close()

    def fetch_one(self, sql, params=None):

        conn = self.get_conn()
        cursor = conn.cursor()

        cursor.execute(sql, params)

        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result

    def fetch_all(self, sql, params=None):

        conn = self.get_conn()
        cursor = conn.cursor()

        cursor.execute(sql, params)

        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result