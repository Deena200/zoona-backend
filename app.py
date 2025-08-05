from flask import Flask, request, jsonify
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

# Replace these with your Zoho credentials
sender_email = "contact@zoonatech.in"
sender_password = "Xmm4RrYd6gG2"  
@app.route('/')
def home():
    return "Zoona Backend Live!"

@app.route('/send-welcome', methods=['POST'])
def send_welcome():
    data = request.get_json()
    recipient_email = data.get('email')
    name = data.get('name', 'User')

    if not recipient_email:
        return jsonify({'error': 'Email is required'}), 400

    subject = "Welcome to Zoona Technologies! Let’s Build Something Great Together "
    body = f"""Hi {name},

🌟 Welcome to Zoona Technologies! 🌟

We're thrilled to have you join our growing community of innovators.
At Zoona, we believe in building smarter solutions with soul — and you’re now part of that mission.

If you have any questions or ideas, we’re just an email away.

Warm regards,  
Team Zoona  
contact@zoonatech.in  
www.zoonatech.in
"""

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email

    try:
        with smtplib.SMTP_SSL('smtp.zoho.com', 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
        return jsonify({'message': 'Welcome email sent!'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

