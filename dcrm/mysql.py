import mysql.connector
database = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)
##Preparar un cursosr para recorrer las filas y las columnas

cursorObject = database.cursor() ##Se crea un cursosr para ejecutar comandos SQL

cursorObject.execute("Create database cliente") ##Se ejecuta el comando sql que crea la base de datos

print("Database created successfully") #Se imprime un mensaje de confirmación
