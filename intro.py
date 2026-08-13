import mysql.connector

connector = mysql.connector.connect(
    host = "localhost",
        user = "root",
        password = "root",
        database ="company2_db"
)

if connector.is_connected():
    print("database connected")


cursor = connector.cursor()
# cursor.execute("select* from sample")
# rows = cursor.fetchall()
# for i in rows:
#     print(i)
cursor.execute("select location,count(*) from sample group by location")
rows = cursor.fetchall()
for i in rows:
    print(i)

cursor.close()
connector.close()