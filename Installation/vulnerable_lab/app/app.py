from flask import Flask, request, render_template_string
import mysql.connector
import time

app = Flask(__name__)

def get_db_connection():
    # Attente pour que la DB soit prête
    for i in range(10):
        try:
            return mysql.connector.connect(
                host="db",
                user="admin",
                password="admin_password",
                database="yeltech_db"
            )
        except:
            time.sleep(2)
    return None

@app.route('/')
def index():
    return '''
        <h1>YelTech Internal User Search</h1>
        <form action="/search" method="get">
            Search Username: <input type="text" name="username">
            <input type="submit" value="Search">
        </form>
        <hr>
        <p><i>Note: System for internal use only.</i></p>
    '''

@app.route('/search')
def search():
    username = request.args.get('username', '')
    
    # LA PLUS CLASSIQUE DES VULNÉRABILITÉS
    query = "SELECT username, email, role FROM users WHERE username = '" + username + "'"
    
    conn = get_db_connection()
    if conn is None:
        return "Database Connection Error", 500
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        
        output = "<h2>YelTech Search Results</h2>"
        output += "<table border='1'><tr><th>Username</th><th>Email</th><th>Role</th></tr>"
        for row in results:
            output += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr>"
        output += "</table><br><a href='/'>Back</a>"
        return render_template_string(output)
        
    except Exception as e:
        # TRÈS IMPORTANT : On renvoie l'erreur SQL au navigateur.
        # Cela permet à sqlmap d'utiliser la technique 'Error-based'
        return f"<h3>SQL Error:</h3><pre>{str(e)}</pre><br>Query: <code>{query}</code>", 500
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
