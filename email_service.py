import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# --- Load Email Credentials from Environment Variables ---
# This securely loads your email configuration from the .env file.
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))  # Use port 587 as a default
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")


def send_otp_email(recipient_email: str, user_name: str, otp: str):
    """
    Sends a formatted HTML email containing the OTP to the user.

    Args:
        recipient_email (str): The user's email address.
        user_name (str): The user's name, for a personal touch.
        otp (str): The 6-digit One-Time Password.
    """
    # --- Basic Validation ---
    if not all([EMAIL_HOST, EMAIL_PORT, EMAIL_USER, EMAIL_PASS]):
        print("ERROR: Email server credentials are not configured in the .env file.")
        # In a real application, you might raise an exception here.
        # For this project, we'll just prevent it from crashing.
        return

    # --- Create the Email Message ---
    message = MIMEMultipart("alternative")
    message["Subject"] = "Your One-Time Password (OTP)"
    message["From"] = f"Your App <{EMAIL_USER}>"
    message["To"] = recipient_email

    # --- Create the HTML content for the email ---
    # Using HTML makes the email look more professional.
    html_body = f"""
    <html>
      <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; color: #333;">
        <div style="max-width: 600px; margin: auto; border: 1px solid #ddd; padding: 30px; border-radius: 8px;">
          <h2 style="color: #0056b3;">Hello, {user_name}!</h2>
          <p>Thank you for using our service. Please use the following One-Time Password (OTP) to complete your login. This OTP is valid for 5 minutes.</p>
          <div style="text-align: center; margin: 30px 0;">
            <span style="font-size: 24px; font-weight: bold; letter-spacing: 5px; background-color: #f0f0f0; padding: 15px 25px; border-radius: 5px;">
              {otp}
            </span>
          </div>
          <p>If you did not request this OTP, please ignore this email or contact our support team.</p>
          <hr style="border: none; border-top: 1px solid #ddd; margin-top: 30px;">
          <p style="font-size: 12px; color: #888; text-align: center;">This is an automated message. Please do not reply.</p>
        </div>
      </body>
    </html>
    """

    # Attach the HTML body to the email message
    message.attach(MIMEText(html_body, "html"))

    # --- Send the Email using SMTP ---
    try:
        # Use a context manager for automatic connection handling
        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
            server.starttls()  # Upgrade the connection to a secure TLS connection
            server.login(EMAIL_USER, EMAIL_PASS)  # Log in to your email account
            server.sendmail(
                EMAIL_USER, recipient_email, message.as_string()
            )
        print(f"Successfully sent OTP to {recipient_email}")
    except smtplib.SMTPAuthenticationError:
        print(
            f"ERROR: Failed to send email to {recipient_email}. The username/password is incorrect. Check your .env file and ensure you are using a Gmail App Password if using Gmail.")
    except Exception as e:
        # Catch any other exceptions (e.g., connection errors)
        print(f"ERROR: Failed to send email to {recipient_email}. Error: {e}")

