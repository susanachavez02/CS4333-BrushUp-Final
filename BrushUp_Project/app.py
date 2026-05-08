from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'brushup_key'

# MySQL Configuration (Update with your AWS details later)
# app.py
app.config['MYSQL_HOST'] = '3.14.82.27' 
app.config['MYSQL_USER'] = 'admin'
app.config['MYSQL_PASSWORD'] = 'YourStrongPassword123'
app.config['MYSQL_DB'] = 'brushup_db'

mysql = MySQL(app)

# RETRIEVAL 1: View Available Projects (Marketplace)
@app.route('/')
def marketplace():  # Change this from 'index' to 'marketplace'
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM Projects WHERE status = 'Available'")
    projects = cur.fetchall()
    cur.close()
    return render_template('index.html', projects=projects)

# UPDATE 1: Post a New Project (Insertion)
@app.route('/post', methods=['GET', 'POST'])
def post_project():
    if request.method == 'POST':
        # This part runs when you click 'Submit'
        title = request.form['title']
        desc = request.form['description']
        budget = request.form['budget']
        
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO Projects (client_id, title, description, budget) VALUES (%s, %s, %s, %s)", 
                    (1, title, desc, budget))
        mysql.connection.commit()
        cur.close()
        return redirect(url_for('marketplace'))
    
    # This part runs when you just visit the URL
    return render_template('post_project.html')
# Route to Update status (Update Task)
@app.route('/complete/<int:project_id>', methods=['POST'])
def complete_project(project_id):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE Projects SET status = 'Completed' WHERE project_id = %s", (project_id,))
    mysql.connection.commit()
    cur.close()
    flash('Project marked as completed!')
    return redirect(url_for('marketplace'))

# Route to Delete a project (Deletion Task)
@app.route('/delete/<int:project_id>', methods=['POST'])
def delete_project(project_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM Projects WHERE project_id = %s", (project_id,))
    mysql.connection.commit()
    cur.close()
    flash('Project deleted successfully!')
    return redirect(url_for('marketplace'))

if __name__ == '__main__':
    # Using 0.0.0.0 allows the container to forward the port to your browser
    app.run(debug=True, host='0.0.0.0', port=5000)