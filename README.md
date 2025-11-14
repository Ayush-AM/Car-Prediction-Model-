# 🚗 Car Price Prediction Model

A machine learning web application that predicts used car prices based on real-world Indian market depreciation factors.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Features

- **Smart Depreciation Logic**: Real-world depreciation based on car age and kilometers driven
- **ML-Powered Predictions**: Random Forest Regressor with 150 estimators
- **10 Car Brands**: Maruti, Tata, Mahindra, Honda, Toyota, Hyundai, Volkswagen, Renault, Chevrolet, Ford
- **Interactive Web UI**: User-friendly Flask web interface
- **Price Range Estimation**: Provides ±8% price range for negotiations
- **Buy/Sell Recommendations**: Smart advice based on car condition

## 📊 Depreciation Model

### Age-Based Depreciation
| Car Age | Depreciation |
|---------|-------------|
| 0-6 months | 5% |
| 6 months-1 year | 15% |
| 1-2 years | 20% |
| 2-3 years | 30% |
| 3-4 years | 40% |
| 4-5 years | 50% |
| 5+ years | 50% + 5% per year |

### Kilometer-Based Depreciation
| Kilometers Driven | Extra Depreciation |
|-------------------|-------------------|
| Up to 20,000 km | 0% |
| 20,000-40,000 km | 5% |
| 40,000-60,000 km | 10% |
| 60,000-80,000 km | 15% |
| Above 80,000 km | 20% + 2% per 20k km |

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Ayush-AM/Car-Prediction-Model-.git
cd Car-Prediction-Model-
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Train the model**
```bash
python model_training.py
```

4. **Run the web application**
```bash
python app.py
```

5. **Open your browser**
```
http://localhost:5000
```

### One-Click Setup

**Windows:**
```bash
RUN.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh && ./run.sh
```

## 📁 Project Structure

```
Car-Prediction-Model-/
├── app.py                      # Flask web application
├── model_training.py           # ML model training script
├── requirements.txt            # Python dependencies
├── RUN.bat                     # Windows launcher
├── run.sh                      # Linux/Mac launcher
├── SETUP_GUIDE.md             # Detailed setup instructions
├── data/
│   └── sample_car_data.csv    # Training dataset
├── templates/
│   ├── index.html             # Input form page
│   └── result.html            # Results page
├── car_price_model.pkl        # Trained model (generated)
└── encoders.pkl               # Label encoders (generated)
```

## 🧠 Model Details

- **Algorithm**: Random Forest Regressor
- **Estimators**: 150 trees
- **Max Depth**: 20
- **Features**: 11 (year, km_driven, mileage, engine, power, seats, car_age, company, fuel_type, transmission, owner)
- **Preprocessing**: Label encoding for categorical variables
- **Evaluation**: MAE and R² score with depreciation adjustments

### Feature Importance
1. Power (53.5%)
2. Year (14.7%)
3. Car Age (12.9%)
4. Engine (7.5%)
5. Kilometers Driven (4.4%)

## 💻 Usage

1. Select car company from dropdown
2. Enter manufacturing year (2000-2024)
3. Input kilometers driven
4. Choose fuel type (Petrol/Diesel/CNG/Electric)
5. Select transmission type (Manual/Automatic)
6. Choose owner type (First/Second/Third/Fourth & Above)
7. Enter mileage (kmpl), engine (CC), power (bhp), and seats
8. Click "Predict Price"
9. Get instant price prediction with range and buying/selling advice

## 📈 Model Performance

- **Mean Absolute Error**: ₹323,219.66
- **R² Score**: -1.785 (with depreciation adjustments)
- **Training Data**: 100+ car samples
- **Test Split**: 80-20 train-test split

## 🛠️ Technologies Used

- **Backend**: Python, Flask
- **ML Libraries**: scikit-learn, pandas, numpy
- **Frontend**: HTML, Bootstrap 5, CSS
- **Model Persistence**: pickle

## 📝 API Endpoints

- `GET /` - Home page with input form
- `POST /predict` - Price prediction endpoint

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Ayush**
- GitHub: [@Ayush-AM](https://github.com/Ayush-AM)

## 🙏 Acknowledgments

- Dataset sourced from Indian used car market data
- Depreciation logic based on real-world Indian automotive market trends
- Built with scikit-learn and Flask

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

⭐ Star this repository if you find it helpful!
