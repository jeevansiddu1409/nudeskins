from flask import Flask, render_template, request
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/send', methods=['POST'])
def send():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    body = f"""
    New Enquiry from Nudeskins Website:
    Name: {name}
    Email: {email}
    Message: {message}
    """

    msg = MIMEText(body)
    msg['Subject'] = 'New Enquiry - Nudeskins'
    msg['From'] = 'your-email@gmail.com'
    msg['To'] = 'vudayagirijeevansiddu@gmail.com'

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login('your-email@gmail.com', 'your-app-password')
    server.send_message(msg)
    server.quit()

    return "Enquiry Sent Successfully!"

if __name__ == '__main__':
    app.run(debug=True)
