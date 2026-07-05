#Create API
import flask
from flask import Flask, render_template  # flask is class ,Flask is Library
from torch.utils.hipify.constants import API_FFT

my_app = Flask(__name__) #__name__ denotes current file
# @my_app.route("/")
# def hello():
#     # return render_template("test_HTML file.html", name="Chella")
#       return "welcome to my first web page using Python"

@my_app.route(r"/login")
def login():
    # return render_template("test_HTML file.html", name="Chella")
      return "welcome to my Login page"
if __name__ =="__main__":
    my_app.run()
# Flask
# Frameworks for creating API:
#     1.Flask --lightweight simple API
#     2.Bottle --old
#     3.Tornado --old
#     4.Django -- MVT
#    MVT stands for Model(DB)–View(UI)–Template()HTML pages. It is the architecture used by Django to organize web applications.


