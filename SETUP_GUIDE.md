# 🚀 Setup Guide - Car Price Predictor

## After Extracting the Compressed File

### Step 1: Extract the ZIP file
Extract all files to a folder (e.g., `car-price-predictor`)

### Step 2: Open Terminal/Command Prompt
Navigate to the extracted folder:
```bash
cd path/to/car-price-predictor
```

### Step 3: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Train the Model (First Time Only)
```bash
python model_training.py
```
This will create:
- `car_price_model.pkl` (trained model)
- `encoders.pkl` (label encoders)

### Step 5: Run the Web Application
```bash
python app.py
```

### Step 6: Open Browser
Go to: `http://localhost:5000`

---

## 📁 Required Files (Check After Extraction)
- ✅ `app.py`
- ✅ `model_training.py`
- ✅ `requirements.txt`
- ✅ `data/sample_car_data.csv`
- ✅ `templates/index.html`
- ✅ `templates/result.html`

## ⚠️ Important Notes
1. **Python Version**: Requires Python 3.7 or higher
2. **First Run**: Always run `model_training.py` before `app.py`
3. **Port Conflict**: If port 5000 is busy, the app will show an error
4. **Model Files**: `car_price_model.pkl` and `encoders.pkl` are generated after training

## 🔧 Troubleshooting

### Issue: "Module not found"
**Solution**: Run `pip install -r requirements.txt`

### Issue: "File not found: car_price_model.pkl"
**Solution**: Run `python model_training.py` first

### Issue: Port 5000 already in use
**Solution**: Edit `app.py`, change last line to:
```python
app.run(debug=True, port=5001)
```

### Issue: CSV file not found
**Solution**: Ensure `data/sample_car_data.csv` exists in the correct folder

---

## 🎯 Quick Start (One-Line Commands)

### Windows:
```cmd
pip install -r requirements.txt && python model_training.py && python app.py
```

### Linux/Mac:
```bash
pip install -r requirements.txt && python model_training.py && python app.py
```

---

## 📊 Features
- Real-world depreciation based on car age (0-5+ years)
- Kilometer-based depreciation (0-80k+ km)
- 10 Indian car brands supported
- Random Forest ML model with 150 estimators
- Instant price predictions with ±8% range
