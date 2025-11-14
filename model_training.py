import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score
import pickle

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
        return 50 + (car_age - 5) * 5  # 5% per year after 5 years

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
        return 20 + ((kms_driven - 80000) // 20000) * 2  # 2% per 20k km after 80k

def train_model():
    # Load data
    df = pd.read_csv('data/sample_car_data.csv')
    
    # Rename columns
    df = df.rename(columns={
        'name': 'company',
        'fuel': 'fuel_type',
        'km_driven': 'kms_driven',
        'max_power (in bph)': 'power',
        'Mileage': 'mileage',
        'Engine (CC)': 'engine'
    })
    
    # Add car_age feature
    df['car_age'] = 2025 - df['year']
    
    # Encode categorical variables
    le_company = LabelEncoder()
    le_fuel = LabelEncoder()
    le_transmission = LabelEncoder()
    le_owner = LabelEncoder()
    
    df['company_encoded'] = le_company.fit_transform(df['company'])
    df['fuel_type_encoded'] = le_fuel.fit_transform(df['fuel_type'])
    df['transmission_encoded'] = le_transmission.fit_transform(df['transmission'])
    df['owner_encoded'] = le_owner.fit_transform(df['owner'])
    
    # Features including car_age
    X = df[['year', 'kms_driven', 'mileage', 'engine', 'power', 'seats', 'car_age',
            'company_encoded', 'fuel_type_encoded', 'transmission_encoded', 'owner_encoded']]
    y = df['selling_price']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train Random Forest model
    rf_model = RandomForestRegressor(n_estimators=150, max_depth=20, min_samples_split=5, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # Evaluate with depreciation adjustments
    y_pred_raw = rf_model.predict(X_test)
    y_pred_adjusted = []
    
    for i, pred in enumerate(y_pred_raw):
        car_age = X_test.iloc[i]['car_age']
        kms = X_test.iloc[i]['kms_driven']
        
        age_dep = get_age_depreciation(car_age)
        km_dep = get_km_depreciation(kms)
        total_dep = min(age_dep + km_dep, 90)  # Cap at 90%
        
        adjusted_price = pred * (1 - total_dep / 100)
        y_pred_adjusted.append(adjusted_price)
    
    y_pred_adjusted = np.array(y_pred_adjusted)
    
    mae = mean_absolute_error(y_test, y_pred_adjusted)
    r2 = r2_score(y_test, y_pred_adjusted)
    
    print(f"\nModel Performance (with depreciation):")
    print(f"Mean Absolute Error: Rs.{mae:,.2f}")
    print(f"R2 Score: {r2:.3f}")
    
    # Feature importance
    feature_names = ['year', 'kms_driven', 'mileage', 'engine', 'power', 'seats', 'car_age',
                     'company', 'fuel_type', 'transmission', 'owner']
    importances = rf_model.feature_importances_
    print(f"\nFeature Importance:")
    for name, importance in sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True):
        print(f"  {name}: {importance:.4f}")
    
    # Save model and encoders
    with open('car_price_model.pkl', 'wb') as f:
        pickle.dump(rf_model, f)
    
    with open('encoders.pkl', 'wb') as f:
        pickle.dump({
            'company': le_company,
            'fuel_type': le_fuel,
            'transmission': le_transmission,
            'owner': le_owner
        }, f)
    
    print("\nModel and encoders saved successfully!")
    return rf_model, {'company': le_company, 'fuel_type': le_fuel, 'transmission': le_transmission, 'owner': le_owner}

if __name__ == "__main__":
    train_model()