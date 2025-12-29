"""
Filename: forms.py
Title: M5_Hwk_3
Description: CAPTCHA
Author: Colorado Online
Student Name: [Enter your full name here]
"""

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

class MyForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    submit = SubmitField('Submit')
