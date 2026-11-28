from flask import Flask, render_template, request # flask= to creates the web app,render_template-to show html pages like index.html,request -to get data from that user submit 
import sqlite3 # lets you create and use a local db file database .db to store user
import pickle # used to load \save python object ,for loading ml model like model.pkl for house prediction 

app = Flask(__name__) #create the flask app tells flask where to find templates and stastic files
@app.route('/') # open the home page
def home():
    return render_template('index.html') # wedsite homepage



def create_database():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

    id INTEGER PRIMARY KEY,

    username TEXT,

    password TEXT

    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(

    id INTEGER PRIMARY KEY,

    username TEXT,

    area INTEGER,

    bedrooms INTEGER,

    price INTEGER

    )
    """)


    conn.commit()

    conn.close()



create_database()
if __name__ == "__main__":#python standard
    app.run(debug=True) # start the flask wedsite server 
    