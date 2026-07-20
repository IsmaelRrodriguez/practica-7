from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db_connection():

    retries = 5
    while retries > 0:
        try:
            connection = mysql.connector.connect(
                host=os.environ.get("DB_HOST", "db"),
                user=os.environ.get("DB_USER", "root"),
                password=os.environ.get("DB_PASSWORD", "root"),
                database=os.environ.get("DB_NAME", "testdb")
            )
            return connection
        except mysql.connector.Error as err:
            retries -= 1
            time.sleep(5) 
    return None

@app.route('/')
def hello_world():
    conn = get_db_connection()
    if conn:
        conn.close()
        return "<h1>Hola Mundo!</h1><p>Conexión a la base de datos MySQL exitosa.</p>"
    else:
        return "<h1>Hola Mundo!</h1><p>Error: No se pudo conectar a MySQL.</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)