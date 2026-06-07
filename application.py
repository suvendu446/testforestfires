import pickle
from flask import Flask,render_template,request
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

app = Flask(__name__)


##import ridge regresor and standard scaler pickle
ridge_model=pickle.load(open('models/ridge.pkl','rb'))
Standard_Scaler=pickle.load(open('models/scaler.pkl','rb'))

@app.route("/")
def index():
    return render_template('index.html')

@app.route('/predictdata', methods =['GET','POST'])
def predict_datapoints():
    if request.method=="POST":
        Temprature=float(request.form.get('Temprature'))
        RH=float(request.form.get('RH'))
        WS=float(request.form.get('WS'))
        Rain=float(request.form.get('Rain'))
        FFMC=float(request.form.get('FFMC'))
        DMC =float(request.form.get('DMC'))
        Classes=float(request.form.get('Classes'))
        Region=float(request.form.get('Region'))
        ISI=float(request.form.get('ISI'))
        new_data_scaled=Standard_Scaler.transform([[Temprature,RH,WS,Rain,FFMC,DMC,ISI,Classes,Region]])

        ##prediction of new data
        result = ridge_model.predict(new_data_scaled)


        return render_template("home.html",results=result[0])
        

    else:
        return render_template("home.html")

if __name__ =="__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
