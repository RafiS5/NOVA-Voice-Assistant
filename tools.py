# Import necessary libraries for tools functionality
import logging 
import os
import smtplib
from livekit.agents import function_tool, RunContext 
import requests 
from langchain_community.tools import DuckDuckGoSearchRun 
from typing import Optional
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

@function_tool()
async def get_weather(
    context: RunContext,
    city: str) -> str:
    """
    Get the current weather for the given city using wttr.in API.
    This is a simple, free weather service that doesn't require API keys.
    """
    try:
        # Make HTTP request to wttr.in for weather data
        response = requests.get(
            f"https://wttr.in/{city}?format=3")
        
        if response.status_code == 200:
            return response.text.strip()
        else:
            logging.error(f"Failed to get weather for {city}: {response.status_code}")
            return f"Could not retrieve weather for {city}. "
    except Exception as e:
        logging.error(f"Failed to get weather for {city}: {e}")
        return f"An error occured while retrieving weather for {city}. "

@function_tool()
async def search_web(
    context: RunContext,
    query: str) -> str:
    """
    Search the web using DuckDuckGo search engine.
    This provides anonymous web search without requiring API keys.
    """
    try:
        # Use DuckDuckGo search tool to get web results
        results = DuckDuckGoSearchRun().run(tool_input=query)
        return results
    except Exception as e:
        logging.error(f"Failed to search the web for {query}: {e}")
        return f"An error occured while searching the web for {query}. "
    
@function_tool()
async def send_email(
    context: RunContext,
    to_email: str,
    subject: str,
    message: str
) -> str:
    """
    Send an email through Gmail SMTP server.
    Requires GMAIL_USER and GMAIL_APP_PASSWORD environment variables.
    
    Args:
        to_email: Recipient email address
        subject: Subject line of the email
        message: Body content of the email
    """
    try:
        # Gmail SMTP server configuration
        smtp_server = "smtp.gmail.com"
        smtp_port = 587

        # Get Gmail credentials from environment variables
        gmail_user = os.getenv("GMAIL_USER")
        gmail_password = os.getenv("GMAIL_APP_PASSWORD")

        # Check if credentials are available
        if not gmail_user or not gmail_password:
            logging.error("Gmail credentials not found in environment variables.")
            return "Email sending failed: Gmail credentials not configured."
        
        # Create email message with proper headers
        msg = MIMEMultipart('alternative')
        msg['From'] = gmail_user
        msg['To'] = to_email
        msg['Subject'] = subject

        # Attach the message body as plain text
        # This was the key fix - previously missing, causing empty emails
        msg.attach(MIMEText(message, 'plain'))

        recipients = [to_email]

        # Connect to Gmail SMTP server with TLS encryption
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Enable encryption
        server.login(gmail_user, gmail_password)

        # Send the email
        text = msg.as_string()
        server.sendmail(gmail_user, recipients, text)
        server.quit()

        logging.info(f"Email sent to {to_email} with subject '{subject}'")
        return f"Email successfully sent to {to_email}."
    
    except smtplib.SMTPAuthenticationError:
        logging.error("Gmail authentication failed")
        return "Email sending failed. Please check your gmail credentials."
    except smtplib.SMTPException as e:
        logging.error(f"SMTP error occurred: {e}")
        return f"Email sending failed: SMTP error - {str(e)}."
    except Exception as e:
        logging.error(f"Failed to send email: {e}")
        return f"An error occurred while sending email: {str(e)}."

