from db import Database

class Mahasiswa:
    def __init__(self, nim, nama, prodi):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi 
    
    def save(self):
        db = Database()
        query = "INSERT INTO mahasiswa (nim, nama, prodi) VALUES (%s, %s, %s)"
        db.execute(query, (self.nim, self.nama, self.prodi))
        db.close()

    @staticmethod
    def getAll():
        db = Database()
        query = "SELECT * FROM mahasiswa"
        return db.execute(query).fetchall()
    