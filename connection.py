import mysql.connector

database = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="gudang"
)

if database.is_connected():
  cursor = database.cursor()

  print("Berhasil terhubung ke database")

  