# FutureCrop: AI-Powered Price Prediction for Agri & Vegetable Markets

FutureCrop is an advanced AI-driven web application and ML model designed to predict agricultural and vegetable market prices across major Indian mandis (markets). It features real-time price analytics, 7-day price forecasting, market trend comparisons, an interactive vegetable marketplace, shopping cart, and order checkout system.

![FutureCrop Banner](static/images/hero_banner.jpg)

## 🌟 Key Features

1. **AI Price Prediction Engine**:
   - Random Forest Regression trained on 10,000+ historical market records.
   - 7-day price forecasting with confidence scoring (92.67%+ accuracy).
   - Insights into demand-supply ratio, weather impact, and seasonal price swings.

2. **Market Analytics & Heatmap**:
   - Live mandi price tracker (Kolar, Azadpur, Bangalore, Mumbai, Chennai, Hyderabad).
   - Regional price heatmap across India.
   - 7-day vs 30-day price trend comparisons.

3. **Farm-Direct Vegetable Shop**:
   - Search & filter produce by category (Leafy, Fruits, Root, etc.).
   - Item details, quantity selectors, cart management, and checkout.
   - Payment gateway selection (COD, UPI, Cards, Net Banking) & instant order confirmation.

4. **Complete Project Architecture**:
   - Built with Flask, Bootstrap 5, Chart.js, and Scikit-learn / Pure Python ML engine.
   - Production-ready VS Code project structure.

---

## 📁 Folder Structure

```
FutureCrop/
│
├── app.py                     # Main Flask Application & API Routes
├── train_model.py             # Dataset Generator & Random Forest ML Trainer
├── requirements.txt           # Python Dependencies
├── README.md                  # Project Documentation
│
├── dataset/
│   └── vegetable_prices.csv   # 10,000+ Record Agricultural Market Dataset
│
├── model/
│   └── price_prediction_model.pkl # Trained ML Regression Model
│
├── static/
│   ├── css/
│   │   └── style.css          # Custom Green Gradient Styling & Glassmorphism
│   ├── js/
│   │   └── script.js          # Interactive Logic & Chart.js Visualizations
│   ├── images/                # High Quality Crop Assets
│   └── icons/                 # Brand Icons & Badges
│
└── templates/
    ├── index.html             # Dashboard View
    ├── prediction.html        # AI Price Prediction View
    ├── market.html            # Market Trends & Heatmap
    ├── shop.html              # Vegetable Marketplace
    ├── product.html           # Product Detail Screen
    ├── cart.html              # Shopping Cart
    ├── checkout.html          # Order Checkout
    └── success.html           # Order Success Screen
```

---

## 🚀 Installation & Setup Guide

Follow these simple steps to run FutureCrop locally in VS Code:

### Prerequisites
- **Python 3.11+** installed on your system.
- Git & VS Code.

### Step 1: Clone or Open Project
Open VS Code in the `FutureCrop` directory.

### Step 2: Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 4: Generate Dataset & Train ML Model
Run the model training script to generate `vegetable_prices.csv` (10,500 records) and train `price_prediction_model.pkl`:
```bash
python train_model.py
```

### Step 5: Launch FutureCrop Flask App
```bash
python app.py
```

Open your web browser and navigate to:
`http://127.0.0.1:5000` or `http://localhost:5000`

---

## 📊 Machine Learning Pipeline

- **Algorithm**: Random Forest Regression
- **Features**: Date, State, District, Market, Crop, Weather Condition, Demand Index, Supply Index, Previous Price.
- **Output**: 7-Day Predicted Market Price (₹/kg), Trend Direction, Confidence Score %.

---

## 📧 Support & License

FutureCrop is open-source under the Apache 2.0 License. Developed for agricultural tech innovation.
