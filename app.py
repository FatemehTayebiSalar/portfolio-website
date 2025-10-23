from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
import os
from dotenv import load_dotenv

app = Flask(__name__)

load_dotenv()
email = os.getenv('EMAIL_USER')
password = os.getenv('EMAIL_PASSWORD')

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = email
app.config['MAIL_PASSWORD'] = password
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True


mail = Mail(app)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact', methods = ["POST" , "GET"])
def contact():
    if request.method == 'POST':
        name = request.form["name"]
        s_email = request.form["email"]
        phone = request.form["phone"]
        company = request.form["company"]
        project_type = request.form["project_type"]
        project_description = request.form["project_description"]
        budget = request.form["budget"]
        timeline = request.form["timeline"]
        contact_method = request.form["contact_method"]

        msg = Message("Message From Your Portfolio Website", sender = s_email, recipients = [email] )
        msg.body = f'''
            Name: {name}
            Email: {s_email}
            Company: {company}
            Phone: {phone}
            Project type: {project_type}
            Project description: {project_description}
            Budget: {budget}
            Timeline: {timeline}
            Contact method: {contact_method}
            '''
        try:
            mail.send(msg)
            return render_template('contact.html', success=1)
        except Exception as e:
            print("Mail send failed:", e)  # Log or handle email failure
            return render_template('contact.html', success=0)
    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)