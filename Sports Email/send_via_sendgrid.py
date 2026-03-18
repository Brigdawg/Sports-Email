#!/usr/bin/env python3
"""
Send email via SendGrid API
Professional, reliable email delivery with no authentication headaches
"""

import sys
import os
from datetime import datetime
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content

# SendGrid API Key — set via environment variable: export SENDGRID_API_KEY="SG.your_key_here"
SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY", "")

def send_email_via_sendgrid(html_file, from_email, to_emails):
    """
    Send email using SendGrid API
    
    Args:
        html_file: Path to HTML file to send
        from_email: Sender email address
        to_emails: List of email addresses or comma-separated string
    """
    
    # Parse recipient emails
    if isinstance(to_emails, str):
        to_emails_list = [e.strip() for e in to_emails.split(',')]
    else:
        to_emails_list = to_emails
    
    # Read HTML content
    with open(html_file, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    # Create subject
    subject = f"Brigdawg's Sports - {datetime.now().strftime('%B %d, %Y')}"
    
    if not SENDGRID_API_KEY:
        print("❌ SENDGRID_API_KEY is not set. Export it as an environment variable.")
        return False

    print(f"📧 Sending email via SendGrid...")
    print(f"   From: {from_email}")
    print(f"   To: {', '.join(to_emails_list)}")
    
    try:
        # Create SendGrid message
        message = Mail(
            from_email=Email(from_email),
            to_emails=[To(email) for email in to_emails_list],
            subject=subject,
            html_content=Content("text/html", html_content)
        )
        
        # Send via SendGrid
        sg = SendGridAPIClient(api_key=SENDGRID_API_KEY)
        response = sg.send(message)
        
        if response.status_code == 202:
            print(f"✅ Email sent successfully!")
            print(f"📬 Check your inbox for 'Brigdawg's Sports'!")
            return True
        else:
            print(f"⚠️  Unexpected response: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error sending email: {str(e)}")
        return False


if __name__ == "__main__":
    if not SENDGRID_API_KEY:
        print("Error: SENDGRID_API_KEY environment variable is not set.")
        print("Set it with: export SENDGRID_API_KEY='SG.your_key_here'")
        sys.exit(1)
    if len(sys.argv) < 4:
        print("Usage: python3 send_via_sendgrid.py <html_file> <from_email> <to_email1,to_email2>")
        sys.exit(1)
    
    html_file = sys.argv[1]
    from_email = sys.argv[2]
    to_emails = sys.argv[3]
    
    success = send_email_via_sendgrid(html_file, from_email, to_emails)
    sys.exit(0 if success else 1)











