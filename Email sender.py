import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

# === Your Gmail credentials ===
your_email = "nagendrapalla2001@gmail.com"
your_app_password = "hdzjvarctznabrwm"  # App Password (NO spaces)

# === List of recruiters ===
recipients = [
    # {"email": "rajuc11082002@gmail.com", "name": "Recruiter"},
    {"email": "nag050509@gmail.com", "name": "Recruiter 2"},
]

# === Email content ===
subject = "Application for Entry-Level Software Developer Role"
resume_path = "C:/Resumes/Nagendra ResumeS.pdf"  # Ensure this file exists

# === Loop through each recruiter and send email ===
for person in recipients:
    recipient_email = person["email"]
    recruiter_name = person["name"]

    # === Professional email body ===
    body = f"""
Dear {recruiter_name},

        I hope this message finds you well. My name is Nagendra Palla, and I’m a 2024 BTech(ECE) graduate actively seeking entry-level opportunities in software development or related technical roles.

I bring a solid foundation in Python, MySQL, HTML, CSS, and JavaScript, along with hands-on experience in building web applications using Django and working on Machine Learning projects. 
I’m passionate about solving real-world problems through technology and continuously learning new tools and frameworks. I’m also open to relocation and eager to contribute in a collaborative and growth-oriented environment.

If there are any opportunities at your organization that align with my profile, I would be truly grateful if you could consider me or guide me toward the appropriate contact.

Please find my resume attached for your reference. I would welcome the chance to speak further and explore how I can contribute to your team.

Thank you for your time and consideration.

Best regards,  
Nagendra Palla  
Email: nagendrapalla2001@gmail.com  
Phone: +91-6281124114  
LinkedIn: https://www.linkedin.com/in/nagendra-palla-s05/ 
GitHub: https://github.com/Nagendra0518

"""

    try:
        # === Compose the email ===
        msg = MIMEMultipart()
        msg['From'] = your_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        # === Attach your resume ===
        with open(resume_path, "rb") as f:
            part = MIMEApplication(f.read(), Name="Nagendra_Resume.pdf")
            part['Content-Disposition'] = 'attachment; filename="Nagendra_Resume.pdf"'
            msg.attach(part)

        # === Connect and send email ===
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(your_email, your_app_password)
            server.sendmail(your_email, recipient_email, msg.as_string())

        print(f"✅ Email sent to {recipient_email}")
        time.sleep(5)  # Wait to avoid spam filter


    except Exception as e:
        print(f"❌ Failed to send to {recipient_email}: {e}")
