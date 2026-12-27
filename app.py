import api
import secrets
from flask import Flask,render_template,request,redirect,session
from db import Database

app=Flask(__name__)

app.secret_key=secrets.token_hex(32)

dbo=Database()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/perform_registration',methods=['post'])
def perform_registration():
    name=request.form.get('user_name')
    email=request.form.get('user_email')
    password=request.form.get('user_password')

    response=dbo.insert(name,email,password)

    if response:
        return render_template('login.html',message="Registration Successful.kindly login to proceed")
    else:
        return render_template('register.html',message="Email Already Exist")

@app.route('/perform_login',methods=['post'])
def perform_login():
    email=request.form.get('user_email')
    password=request.form.get('user_password')

    response=dbo.search(email,password)

    if response:
        session['logged_in']=1
        return redirect('/profile')
    else:
        return render_template('login.html',message="Incorrect email/password" )

@app.route('/profile')
def profile():
    if session['logged_in']==1:
        return render_template('/profile.html')
    else:
        redirect('/')

@app.route('/ner')
def ner():
    if session['logged_in']==1:
        return render_template('ner.html')
    else:
        redirect('/')

@app.route('/perform_ner',methods=['post'])
def perform_ner():
    if session.get('logged_in') == 1:
        
        text=request.form.get('ner_text','')
        response=api.ner(text)

        return render_template('ner.html',response=response)
    
    return redirect('/')




app.run(debug=True)