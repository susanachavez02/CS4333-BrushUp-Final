from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'brushup_key'

# MySQL Configuration (Update with your AWS details later)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'password'
app.config['MYSQL_DB'] = 'brushup_db'

mysql = MySQL(app)

# RETRIEVAL 1: View Available Projects (Marketplace)
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM Projects WHERE status = 'Available'")
    projects = cur.fetchall()
    cur.close()
    return f"Found {len(projects)} available projects!" # Placeholder for HTML

# UPDATE 1: Post a New Project (Insertion)
@app.route('/post_project', methods=['POST'])
def post_project():
    # Example logic for inserting a tuple 
    title = "Living Room Repaint"
    budget = 500.00
    client_id = 1
    
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO Projects (client_id, title, budget) VALUES (%s, %s, %s)", 
                (client_id, title, budget))
    mysql.connection.commit()
    cur.close()
    return "Project posted successfully!"

# UPDATE 2: Delete a Project (Deletion)
@app.route('/delete_project/<int:id>')
def delete_project(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM Projects WHERE project_id = %s", [id])
    mysql.connection.commit()
    cur.close()
    return f"Project {id} deleted."

if __name__ == '__main__':
    app.run(debug=True)