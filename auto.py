
import smtplib

email = "your_email@gmail.com"
password = "your_app_password"

server = smtplib.SMTP("smtp.gmail.com", 587)

server.starttls()
server.login(email, password)

reciver = [
    "karuna24@navgurukul.org",
    "samira31@gmail.com"
]

sub = "Welcome to Avion"
body = "Python classes will start by tomorrow."

msg = f"Subject: {sub}\n\n{body}"

for recivers in reciver:
    server.sendmail(email, recivers, msg)
    print("Email sent to:", recivers)

server.quit()

print("Done!")
