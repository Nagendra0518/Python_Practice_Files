import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

# === Your Gmail credentials ===
your_email = "nagendrapalla2001@gmail.com"
your_app_password = "mmmidftmfdfdngsn"  # App Password (NO spaces)

# === Recruiter data: Company, Location, Email ===
# recruiters_list.py

recruiters = [
    
    {"company": "Wamo Labs", "location": "", "email": "hiring@wamolabs.com"},
    {"company": "Juvinsoft", "location": "", "email": "hr@juvinsoft.com"},
    {"company": "Coherent Market Insights", "location": "Aundh, Pune", "email": "muskan@coherentmarketinsights.com"},
    {"company": "N-Intelligenz", "location": "", "email": "talent@nintelligenz.com"},
    {"company": "CrossML", "location": "Chandigarh (Onsite)", "email": "careers@crossml.com"},
    {"company": "Cedro", "location": "", "email": "brd@cedro.in"},
    {"company": "Cedro", "location": "", "email": "info@cedro.in"},
    {"company": "Multia", "location": "India", "email": "samhita@multia.in"},
    {"company": "Zomato Dining", "location": "Ahmedabad (Onsite)", "email": "manya.m@zomato.com"},
    {"company": "Inved Research", "location": "Jaipur/Mumbai", "email": "hr@inved.in"},
    {"company": "Mad Brains Technologies LLP", "location": "Mohali", "email": "hr@themadbrains.com"},
    {"company": "Debut Infotech Pvt Ltd.", "location": "Mohali", "email": "hr@debutinfotech.com"},
    {"company": "Electrovese", "location": "Mohali (Work From Office)", "email": "careers@electrovese.com"},
    {"company": "Sarvika", "location": "", "email": "jobs@sarvika.com"},
    {"company": "Syngrow Consulting", "location": "", "email": "rakshita.prabhu@syngrowconsulting.com"},
    {"company": "Kratin Software Solutions", "location": "Nagpur", "email": "hire@truliacare.com"},
    {"company": "Salesforce Partner", "location": "Pune", "email": "careers@saleonconsulting.com"},
    {"company": "We Are", "location": "Jaipur", "email": "veena@xlr8talentsearch.com"},
    {"company": "Weavers Web", "location": "", "email": "saheli.saha@weavers-web.com"},
    {"company": "CueMath", "location": "", "email": "aman.patel@cuemath.com"},
    {"company": "CueMath", "location": "", "email": "aman.patel@cuemath.com"},
    {"company": "ICCS", "location": "Sector 2, Noida", "email": "bipin.duklan@iccs.in"},
    {"company": "Experionglobal", "location": "Trivandrum/Kochi (Hybrid)", "email": "ajimi.j@experionglobal.com"},
    {"company": "Kotibox Global Technologies", "location": "Jaipur", "email": "hrkotiboxglobaltech@gmail.com"},
    {"company": "Aktiv Software", "location": "Sindhu Bhavan, Ahmedabad", "email": "career@aktivsoftware.com"},
    {"company": "Sivarsa", "location": "Bangalore", "email": "shraddha.sai@sivarsa.com"},
    {"company": "IMS Decimal", "location": "Ahmedabad", "email": "zeel.mokaria@imsplgroup.com"},
    {"company": "Gallagher", "location": "Chandigarh", "email": "sunaina.sethi@buck.com"},
    {"company": "Applexus Technologies", "location": "Trivandrum", "email": "suganya.shunmuganadhan@applexus.com"},
    {"company": "Vertoz", "location": "Gurugram", "email": "akanksha.goel@vertoz.com"},
    {"company": "Xiaomi Technology", "location": "Bangalore Office", "email": "rahuls@xiaomi.com"},
    {"company": "MG Tech", "location": "Pune (Magarpatta)", "email": "priyanka.nalage@mgstech.in"},
    {"company": "Excelencia Consulting", "location": "Ascendas IT Park, Taramani, Chennai", "email": "saai.lakshmi@excelenciaconsulting.com"},
    {"company": "Starkflow", "location": "Gurgaon", "email": "anupriya.srivastava@starkflow.co"},
    {"company": "Niyogin AI", "location": "Mumbai", "email": "hiring@niyogin.ai"},
    {"company": "Urban Company", "location": "", "email": "snehamondal@urbancompany.com"},
    {"company": "jrrsafelogic", "location": "SWR, Bangalore Division", "email": "hr@jrrsafelogic.com"},
    {"company": "Stats and Research", "location": "Shreyas Crest, office no. 101, Baner-Sus Road, Pune MH 411045", "email": "hr@statsandresearch.com"},
    {"company": "Not mentioned", "location": "Bangalore", "email": "meghatripathy@prohuman.in"},
    {"company": "Magic Paints (Zar Metamorphose Combine Pvt Ltd)", "location": "Raipur", "email": "hrmanager@magicpaints.in"},
    {"company": "Diraa", "location": "", "email": "ajith@diraa.in"},
    {"company": "ALOIS Solutions", "location": "Bangalore", "email": "kawan.shah@aloissolutions.com"},
    {"company": "ALOIS Solutions", "location": "Bangalore", "email": "akash.shrivastav@aloissolutions.com"},
    {"company": "Cariot Auto (A CARS24 Joint Venture)", "location": "Pune", "email": "hiring@cariotauto.com"},
    {"company": "Centstone", "location": "", "email": "venkatesh.kulkarni@centstone.com"},
    {"company": "WebDesk Solution Private Limited", "location": "Ahmedabad (workfromoffice)", "email": "jobs@webdeskinc.com"},
    {"company": "Kotibox Global Technologies", "location": "Jaipur", "email": "hrkotiboxglobaltech@gmail.com"},
    {"company": "Reliance Industries Limited (RIL)", "location": "", "email": "zenon.soans@ril.com"},
    {"company": "CitiXsys", "location": "Noida", "email": "talent.team@citixsys.com"},
    {"company": "Khan Chacha", "location": "", "email": "data.analyst@khanchacha.com"},
    {"company": "MartLenz Knowledge Services", "location": "Pune, India", "email": "shruti.phatale@martlenz.com"},
    {"company": "Xomic", "location": "", "email": "hr@xomic.co.in"},
    {"company": "QualySec", "location": "Bhubaneswar", "email": "hr@qualysec.com"},
    {"company": "XYZ", "location": "Banani", "email": "ashraf@sheba.xyz"},
    {"company": "Kustodian", "location": "Remote", "email": "harsh@kustodian.life"},
    {"company": "Boston Consulting Group (BCG)", "location": "", "email": "singh.kanishka@bcg.com"},
    {"company": "CodeByte Solutions", "location": "Remote", "email": "hr@codebyte.solutions"},
    {"company": "Not mentioned", "location": "Pune, Maharashtra", "email": "shreya@careermantraedu.in"},
    {"company": "Electrovese", "location": "Mohali (Work From Office)", "email": "careers@electrovese.com"},
    {"company": "Auroim", "location": "", "email": "recruit@auroim.com"},
    {"company": "Sigmoid Analytics", "location": "Whitefield, Bangalore", "email": "anu.s@sigmoidanalytics.com"},
    {"company": "jll", "location": "", "email": "nitin.kumar@jll.com"},
    {"company": "LegUp", "location": "India", "email": "ananthu@legup.in"},
    {"company": "CarioAuto", "location": "", "email": "kartik.joshi@cariotauto.com"},
    {"company": "pbpartners (Policybazaar)", "location": "Gurgaon", "email": "ta@pbpartners.com"},
    {"company": "NinjaTech", "location": "Memnagar, Ahmedabad", "email": "hr@ninjatechnolabs.com"},
    {"company": "artech", "location": "", "email": "shreyash.mohapatra@artech.com"},
    {"company": "SleepyCat's Gurugram office", "location": "", "email": "tanya@sleepycat.in"},
    {"company": "Nugget", "location": "", "email": "nugget-hiring@zomato.com"},
    {"company": "Rang Technologies Inc", "location": "Ahmedabad", "email": "archan.desai1@rangtech.com"},
    {"company": "Shree Maruti Integrated Logistics Services (SMILe)", "location": "Pune", "email": "vedashree.parkhi@shreemaruti.com"},
    {"company": "Auspicious Soft Pvt Ltd", "location": "Mohali, Phase 8A", "email": "nikita@auspicioussoft.com"},
    {"company": "Auroim", "location": "", "email": "recruit@auroim.com"},
    {"company": "Auroim", "location": "", "email": "recruit@auroim.com"},
    {"company": "Decimal Point Analytics Pvt. Ltd.", "location": "", "email": "iffat.shah@decimalpointanalytics.com"},
    {"company": "CrossML", "location": "", "email": "careers@crossml.com"},
    {"company": "Greenrider Tech", "location": "", "email": "alpi.goel@greenridertech.com"},
    {"company": "AEREO", "location": "Bangalore", "email": "abhishek.k@aereo.io"},
    {"company": "Elorstar Trip (Unit of Plan4Demand Services Pvt Ltd)", "location": "Lucknow", "email": "marketing@elorstartrip.com"},
    {"company": "ISCS Tech", "location": "Hyderabad, Telangana", "email": "umabharathi.muthky@iscstech.com"},
    {"company": "SelfCAD", "location": "Bangalore, Mumbai, Delhi, Gurgaon, Kolkata", "email": "nighatmansoori17@gmail.com"},
    {"company": "DigiMantra", "location": "Ludhiana, Punjab", "email": "lovenish.godia@digimantra.com"},
    {"company": "Electromotion E-Vidyut Vehicles Pvt Ltd", "location": "", "email": "hr@evidyut.com"},
    {"company": "Seer Dynamics - Microsoft Solution Partner", "location": "Remote", "email": "pooja.s@seerdynamics.com"},
    {"company": "DigiMantra", "location": "", "email": "nikita.pant@digimantra.com"},
    {"company": "Odoo ERP", "location": "", "email": "mohit.kumar@ksolves.com"},
    {"company": "Policybazaar", "location": "Gurgaon", "email": "navdeepsharma@policybazaar.com"},
    {"company": "Policybazaar", "location": "Gurgaon", "email": "ta@pbpartners.com"},
    {"company": "Softhunters Technology Pvt Ltd", "location": "Mansarovar, Jaipur", "email": "hr@softhunters.in"},
    {"company": "Agency", "location": "Pune", "email": "kashish.s@agential.co"},
    {"company": "Agency", "location": "Pune", "email": "harshavardhan@agential.co"},
    {"company": "Sravathi", "location": "Bommasandra Bangalore", "email": "nagaraj.kulkarni@sravathi.ai"},
    {"company": "Sravathi", "location": "Bommasandra Bangalore", "email": "rajesha.m@sravathi.ai"},
    {"company": "InstaResz", "location": "Hyderabad, India", "email": "avinash.boddu@instaresz.com"},
    {"company": "Growith Digital", "location": "Remote", "email": "info@growithdigital.in"},
    {"company": "Electrovese", "location": "Mohali (Work From Office)", "email": "careers@electrovese.com"},
    {"company": "CodeByte Solutions", "location": "Remote", "email": "hr@codebyte.solutions"},
    {"company": "Founder", "location": "", "email": "ashish.jha.mqe@gmail.com"},
    {"company": "NUNC Systems", "location": "Hyderabad", "email": "hr@nuncsystems.com"},
    {"company": "IT-Geeks (Easy Commerce Apps)", "location": "Indore", "email": "hr@easycommerceapps.com"},
    {"company": "Xiaomi Technology", "location": "Xiaomi Bangalore Office", "email": "rahuls@xiaomi.com"},
    {"company": "mgstech", "location": "Pune (Magarpatta)", "email": "priyanka.nalage@mgstech.in"},
    {"company": "Citixsys", "location": "Noida", "email": "talent.team@citixsys.com"},
    {"company": "OTTplay", "location": "Remote", "email": "amit.singh@htmedialabs.com"},
    {"company": "Zomato", "location": "", "email": "tushar.mohan@zomato.com"},
    

]
    



# === Email content ===
subject = "Application for Entry-Level Software Engineer Role"
resume_path = "c:/Resumes/Nagendra ResumeP.pdf"  # Ensure this path is correct

# === Send email to each recruiter ===
for person in recruiters:
    recipient_email = person["email"]
    company_name = person["company"]
    company_location = person["location"]

    # === Email body customized with company details ===
    body = f"""
Dear Hiring Team at {company_name},

        I hope this message finds you well. My name is Nagendra Palla, and I’m a 2024 BTech(ECE) graduate actively seeking entry-level opportunities in software development or related technical roles.

I bring a solid foundation in Python, MySQL, HTML, CSS, and JavaScript, along with hands-on experience in building web applications using Django and working on Machine Learning projects. 

I’m passionate about solving real-world problems through technology and continuously learning new tools and frameworks. I’m also open to relocation and eager to contribute in a collaborative and growth-oriented environment, including locations such as {company_location}.

If there are any opportunities at {company_name} that align with my profile, I would be truly grateful if you could consider me or guide me toward the appropriate contact.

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

        # === Attach resume ===
        with open(resume_path, "rb") as f:
            part = MIMEApplication(f.read(), Name="Nagendra_Resume.pdf")
            part['Content-Disposition'] = 'attachment; filename="Nagendra_Resume.pdf"'
            msg.attach(part)

        # === Send the email ===
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(your_email, your_app_password)
            server.sendmail(your_email, recipient_email, msg.as_string())

        print(f"✅ Email sent to {recipient_email} ({company_name})")
        time.sleep(5)  # To reduce spam risk

    except Exception as e:
        print(f"❌ Failed to send to {recipient_email}: {e}")
