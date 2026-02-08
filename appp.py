from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def show_tickets():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="VividSeat"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tickets")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    
    html = "<h1>VividSeat Tickets</h1><table border='1'>"
    html += "<tr><th>ID</th><th>Section</th><th>Seat Number</th><th>Price</th></tr>"
    
    for row in rows:
        html += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>${row[3]}</td></tr>"
    
    html += "</table>"
    return html

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000, debug=True)
