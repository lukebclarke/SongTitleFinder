import sqlite3
import base64

class Database:
    def __init__(self, table):
        self.table = table
        self.database = self.table + ".db"
        self.makeTable()

    def makeTable(self):
        with sqlite3.connect(self.database) as connection:
            cursor = connection.cursor()
            cursor.execute(
                f"CREATE TABLE IF NOT EXISTS {self.table} " +
                "(name TEXT PRIMARY KEY, file base64encoded)"
            )
            connection.commit()
            
    def addTrack(self, js):
        with sqlite3.connect(self.database) as connection:
            try:
                cursor = connection.cursor()
                cursor.execute(
                    f"INSERT INTO {self.table} (name, file) VALUES (?, ?)",
                    (js["name"], js["file"])
                )
                connection.commit()
                return cursor.rowcount
            except sqlite3.IntegrityError:
                print("Track already in database")
                return -1
        
    def findTrack(self, name):
        with sqlite3.connect(self.database) as connection:
            cursor = connection.cursor()
            cursor.execute(
                f"SELECT name, file FROM {self.table} WHERE name=?",
                (name,)
            )
            row = cursor.fetchone()
            if row:
                return {"name":row[0],"file":row[1]}
            else:
                return None
            
    def getAllTracks(self):
        tracks = []
        with sqlite3.connect(self.database) as connection:
            cursor = connection.cursor()
            cursor.execute(
                f"SELECT name FROM {self.table}"
            )

            rows = cursor.fetchall()
            tracks = [{"name": row[0]} for row in rows]

            return tracks
        
    def deleteTrack(self, name):
        with sqlite3.connect(self.database) as connection:
            cursor = connection.cursor()
            cursor.execute(
                f"DELETE FROM {self.table} WHERE name=?",
                (name,)
            )
            connection.commit()

            return cursor.rowcount
