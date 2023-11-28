import mysql.connector

database = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="kelompok 2 gacor kali"
)

if database.is_connected():
  cursor = database.cursor()

  print("Berhasil terhubung ke database")

  