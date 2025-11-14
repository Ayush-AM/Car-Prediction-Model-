from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load model and encoders
with open('car_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('encoders.pkl', 'rb') as f:
    encoders = pickle.load(f)

def get_age_depreciation(car_age):
    """Calculate depreciation based on car age"""
    if car_age <= 0.5:
        return 5
    elif car_age <= 1:
        return 15
    elif car_age <= 2:
        return 20
    elif car_age <= 3:
        return 30
    elif car_age <= 4:
        return 40
    elif car_age <= 5:
        return 50
    else:
        return 50 + (car_age - 5) * 5

def get_km_depreciation(kms_driven):
    """Calculate depreciation based on kilometers driven"""
    if kms_driven <= 20000:
        return 0
    elif kms_driven <= 40000:
        return 5
    elif kms_driven <= 60000:
        return 10
    elif kms_driven <= 80000:
        return 15
    else:
        return 20 + ((kms_driven - 80000) // 20000) * 2

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        company = request.form['company']
        year = int(request.form['year'])
        kms_driven = int(request.form['kms_driven'])
        fuel_type = request.form['fuel_type']
        transmission = request.form['transmission']
        owner = request.form['owner']
        mileage = float(request.form['mileage'])
        engine = int(request.form['engine'])
        power = int(request.form['power'])
        seats = int(request.form['seats'])
        
        # Calculate car age
        car_age = 2025 - year
        
        # Encode categorical variables with error handling
        try:
            company_encoded = encoders['company'].transform([company])[0]
        except ValueError:
            return render_template('result.html', error=f"Company '{company}' not supported")
            
        try:
            fuel_encoded = encoders['fuel_type'].transform([fuel_type])[0]
        except ValueError:
            return render_template('result.html', error=f"Fuel type '{fuel_type}' not supported")
            
        try:
            transmission_encoded = encoders['transmission'].transform([transmission])[0]
        except ValueError:
            return render_template('result.html', error=f"Transmission '{transmission}' not supported")
            
        try:
            owner_encoded = encoders['owner'].transform([owner])[0]
        except ValueError:
            return render_template('result.html', error=f"Owner type '{owner}' not supported")
        
        # Create feature array with car_age
        features = np.array([[year, kms_driven, mileage, engine, power, seats, car_age,
                            company_encoded, fuel_encoded, transmission_encoded, owner_encoded]])
        
        # Predict base price
        base_price = model.predict(features)[0]
        
        # Apply depreciation adjustments
        age_dep = get_age_depreciation(car_age)
        km_dep = get_km_depreciation(kms_driven)
        total_dep = min(age_dep + km_dep, 90)
        
        predicted_price = base_price * (1 - total_dep / 100)
        
        # Calculate price range (±8%)
        price_min = predicted_price * 0.92
        price_max = predicted_price * 1.08
        
        # Buying/Selling advice
        if car_age <= 3 and kms_driven <= 40000:
            advice = "Excellent condition - Good time to sell at premium"
        elif car_age <= 5 and kms_driven <= 60000:
            advice = "Fair market value - Reasonable for buying/selling"
        elif car_age <= 8 and kms_driven <= 100000:
            advice = "Moderate depreciation - Good buying opportunity"
        else:
            advice = "High depreciation - Best for budget buyers"
        
        return render_template('result.html', 
                             predicted_price=int(predicted_price),
                             price_min=int(price_min),
                             price_max=int(price_max),
                             advice=advice,
                             depreciation_info={
                                 'age_dep': age_dep,
                                 'km_dep': km_dep,
                                 'total_dep': total_dep
                             },
                             car_details={
                                 'company': company,
                                 'year': year,
                                 'kms_driven': kms_driven,
                                 'fuel_type': fuel_type,
                                 'car_age': car_age
                             })
    
    except Exception as e:
        return render_template('result.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True)