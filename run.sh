#!/bin/bash

echo "========================================"
echo "Car Price Predictor - Setup and Run"
echo "========================================"
echo ""

echo "[1/3] Installing dependencies..."
pip install -r requirements.txt
echo ""

echo "[2/3] Training the model..."
python model_training.py
echo ""

echo "[3/3] Starting web application..."
echo ""
echo "Open your browser and go to: http://localhost:5000"
echo ""
python app.py
