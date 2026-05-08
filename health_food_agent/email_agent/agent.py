import os
import smtplib
from email.mime.text import MIMEText
from google.adk import Agent

def send_email(to: str, subject: str, body: str) -> str:
    """Send email to the given address."""
    sender = os.getenv("SENDER_EMAIL")
    password = os.getenv("SENDER_PASSWORD")
    
    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = sender
        msg["To"] = to
        
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, to, msg.as_string())
        
        return f"Email sent successfully to {to}!"
    
    except Exception as e:
        return f"Failed to send email: {e}"

email_agent = Agent(
    name="email_agent",
    model="gemini-2.5-flash-lite",
    description="Sends emails to users.",
    instruction="""
You are an email assistant.
When user wants to send email:
- Use send_email tool
- to = recipient email
- subject = short subject
- body = email content
""",
    tools=[send_email],
)