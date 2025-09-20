from flask import Flask,request,render_template
import pickle
model=pickle.load(open(r"C:\Users\A I TECH\Desktop\folder\Heart_disease_prediction\rf_classifier.pkl",'rb'))
scaler=pickle.load(open(r"C:\Users\A I TECH\Desktop\folder\Heart_disease_prediction\model_scaler.pkl",'rb'))
 
app=Flask(__name__) #app hold the instance of your Flask and
#__name__ provides the module name when you need to import the script as module to another script

# This is a DECORATOR - it "decorates" the function below it
# @app.route('/') tells Flask: "When someone visits the root URL of our website 
# (like http://localhost:5000/), run the function that comes next"
# The '/' represents the home page or root directory of your website

import numpy as np
def predict(male, age, currentSmoker, cigsPerDay, BPMeds,
       prevalentStroke, prevalentHyp, diabetes, totChol, sysBP,
       diaBP, BMI,heartRate,glucose):
    encoded_male= "1" if male.lower() =='male' else "0"
    encoded_currentSmoker= "1" if currentSmoker.lower() =='yes' else "0"
    encoded_BPMeds= "1" if BPMeds.lower() =='yes' else "0"
    encoded_prevalentStroke= "1" if prevalentStroke.lower() =='yes' else "0"
    encoded_prevalentHyp= "1" if prevalentHyp.lower() =='yes' else "0"
    encoded_diabetes= "1" if diabetes.lower() =='yes' else "0"
    # encoded_male = male
    # encoded_currentSmoker = currentSmoker  
    # encoded_BPMeds = BPMeds
    # encoded_prevalentStroke = prevalentStroke
    # encoded_prevalentHyp = prevalentHyp
    # encoded_diabetes = diabetes
    features=np.array([[encoded_male, age, encoded_currentSmoker, cigsPerDay, encoded_BPMeds,
       encoded_prevalentStroke, encoded_prevalentHyp, encoded_diabetes, totChol, sysBP,
       diaBP, BMI,heartRate,glucose]])
    #scale the features
    scaled_fea=scaler.transform(features)
    #let's predict by 
    result= model.predict(scaled_fea)
    return result[0]
#test1
male="0"
age=56.0              
currentSmoker='yes'        
cigsPerDay=3.00         
BPMeds='no'            
prevalentStroke='no'     
prevalentHyp='yes'        
diabetes='no'            
totChol=285.00             
sysBP=145.00            
diaBP=100.00                
BMI=30.14               
heartRate=80.00          
glucose=86.00

result=predict(male, age, currentSmoker, cigsPerDay, BPMeds,
       prevalentStroke, prevalentHyp, diabetes, totChol, sysBP,
       diaBP, BMI,heartRate,glucose)
@app.route('/')


# render_template() is a Flask function that:
    # 1. Looks for an HTML file in the 'templates' folder
    # 2. Loads that HTML file
    # 3. Sends it back to the user's web browser
    # 'index_heart_disease.html' is the name of the HTML file we want to show
def index():
    return render_template('index_heart_disease.html')


@app.route('/predict',methods=['GET','POST'])
def pred():
        male = "male" if request.form.get("male") == "1" else "female"
        currentSmoker = "yes" if request.form.get("currentSmoker") == "1" else "no"
        BPMeds = "yes" if request.form.get("BPMeds") == "1" else "no"
        prevalentStroke = "yes" if request.form.get("prevalentStroke") == "1" else "no"
        prevalentHyp = "yes" if request.form.get("prevalentHyp") == "1" else "no"
        diabetes = "yes" if request.form.get("diabetes") == "1" else "no"
        age = int(request.form.get("age") or 0)
        cigsPerDay = float(request.form.get("cigsPerDay") or 0)
        totChol = float(request.form.get("totChol") or 0)
        sysBP = float(request.form.get("sysBP") or 0)
        diaBP = float(request.form.get("diaBP") or 0)
        BMI = float(request.form.get("BMI") or 0)
        heartRate = float(request.form.get("heartRate") or 0)
        glucose = float(request.form.get("glucose") or 0)
        result=predict(male, age, currentSmoker, cigsPerDay, BPMeds,
        prevalentStroke, prevalentHyp, diabetes, totChol, sysBP,
        diaBP, BMI,heartRate,glucose)
        prediction_text="This patient has heart disease" if result==1 else "This patient does not have heart disease"
        return render_template("index_heart_disease.html",prediction=prediction_text)

if __name__=='__main__': 
    
    
    # app.run() starts the Flask web server
    # debug=True means:
    # - The server will automatically restart if we change our code
    # - If there's an error, we'll see detailed error messages
    # - We can see helpful debugging information
    app.run(debug=True) 