import smtplib
from email.mime.text import MIMEText

sender_email = "safrinbanuj2405@gmail.com"           # Your Gmail address
app_password = "lhutiuppzufcifas"         # 16-character App Password
receiver_email = "banuj2405@gmail.com"     # Receiver's email address

#Email Content
subject = "Reminder: Meeting Today!"
body = "Hello! This is a friendly reminder about today's meeting at 12:00PM."

#Create the Email
msg = MIMEText(body)
msg["Subject"] = subject
msg["From"] = sender_email
msg["To"] = receiver_email

#Send the Email
try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()  # Start TLS encryption
        server.login(sender_email, app_password)
        server.send_message(msg)
        print("Email sent successfully!")
except Exception as e:
    print("Error sending email:", e)
