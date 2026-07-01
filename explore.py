import sqlite3

conn = sqlite3.connect('Chinook_Sqlite.sqlite')
cursor = conn.cursor()

cursor.execute('SELECT name FROM SQLite_master WHERE type="table"')
tables = cursor.fetchall()
print('Tables: ', tables)

cursor.execute('Select * FROM Customer LIMIT 5')
print(cursor.fetchall())

conn.close()