"""
Filename: __init__.py
Title: M5_Hwk_3
Description: CAPTCHA
Author: Colorado Online
Student Name: [Enter your full name here]
"""

from flask import Flask

app = Flask('reCAPTCHA')

# consider using an ENVIRONMENT VARIABLE to improve security
app.secret_key = 'you-will-never-guess'

# TODO: enter your reCAPTCHA keys below
# consider using an ENVIRONMENT VARIABLE to improve security
app.config['RECAPTCHA_PUBLIC_KEY'] = 'enter-your-site-key'
app.config['RECAPTCHA_PRIVATE_KEY'] = 'enter-your-secret-key'

from app import routes