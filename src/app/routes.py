"""
Filename: routes.py
Title: M5_Hwk_3
Description: CAPTCHA
Author: Colorado Online
Student Name: [Enter your full name here]
"""

from app import app
from flask import render_template, redirect, url_for, request
from app.forms import MyForm
import requests

@app.route('/', methods=['GET','POST'])
def index():
    form = MyForm()
    if form.validate_on_submit():
        recaptcha_response = request.form.get('g-recaptcha-response')
        data = {
            'secret': app.config['RECAPTCHA_PRIVATE_KEY'],
            'response': recaptcha_response
        }
        r = requests.post('https://www.google.com/recaptcha/api/siteverify', data=data)
        result = r.json()
        if result['success']:
            return 'Form successfully submitted!'
        else:
            return 'reCAPTCHA verification failed. Please try again.'
    return render_template('index.html', form=form, site_key=app.config['RECAPTCHA_PUBLIC_KEY'])
