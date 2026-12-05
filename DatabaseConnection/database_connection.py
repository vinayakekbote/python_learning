import mysql.connector

connect = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "1234",
    database = "cars"
)

print("connected successfully")
cursor = connect.cursor();

query = "insert into car(car_id, car_name) values (%s, %s)"

values = (5, "mahindra")
cursor.execute(query, values)
connect.commit()


cursor.execute("select * from car")
databases = cursor.fetchall()
for i in databases:
    print(i)


cursor.close()
connect.close()
