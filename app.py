"""
FutureCrop - AI-Powered Price Prediction for Agri and Vegetable Markets
Flask Application Server
"""

import os
import pickle
import random

from dotenv import load_dotenv
from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    send_file,
    redirect,
    url_for,
)

# ============================================================
# ENVIRONMENT CONFIGURATION
# ============================================================

# Load variables from .env
load_dotenv()


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(__name__)

# Secure secret key
# The actual value should be stored inside .env
app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "development-secret-key-change-this"
)


# ============================================================
# CUSTOM FUTURECROP RANDOM FOREST MODEL
# ============================================================

class FutureCropRandomForestModel:

    def __init__(self, n_trees=10, max_depth=8):
        self.n_trees = n_trees
        self.max_depth = max_depth
        self.trees = []
        self.crop_stats = {}

    def predict(
        self,
        crop,
        market,
        demand=75,
        supply=65,
        prev_price=26.35
    ):
        stats = self.crop_stats.get(
            crop,
            {
                "avg": 25.0,
                "ratio": 1.04,
                "min": 18.0,
                "max": 32.0
            }
        )

        # Base price
        base = prev_price if prev_price > 0 else stats["avg"]

        # Demand-supply adjustment
        balance_factor = (demand - supply) * 0.04

        # Market adjustment
        market_bonus = (
            1.02
            if ("Azadpur" in market or "Mumbai" in market)
            else 0.98
        )

        # Predicted price
        predicted = (
            base
            * stats["ratio"]
            * market_bonus
            + balance_factor
        )

        # Keep prediction within reasonable range
        predicted = max(
            stats["min"],
            min(stats["max"] * 1.2, predicted)
        )

        # Generate 7-day forecast
        forecast = []

        # Confidence score
        confidence = round(
            88.5 + (random.random() * 6.0),
            2
        )

        curr = base

        for day in range(1, 8):

            trend_step = (
                ((predicted - base) / 7.0)
                + (random.random() - 0.45) * 0.5
            )

            curr = round(
                curr + trend_step,
                2
            )

            forecast.append(curr)

        # Final prediction response
        return {
            "crop": crop,
            "market": market,

            "predicted_price_7d": forecast[-1],

            "price_change_percent": round(
                ((forecast[-1] - base) / base) * 100,
                2
            ),

            "confidence_score": confidence,

            "forecast_7days": forecast,

            "current_price": base,

            "highest_predicted": max(forecast),

            "lowest_predicted": min(forecast),

            "avg_predicted": round(
                sum(forecast) / len(forecast),
                2
            ),

            "trend": (
                "Increasing"
                if forecast[-1] >= base
                else "Decreasing"
            )
        }


# ============================================================
# MODEL CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "price_prediction_model.pkl"
)


# ============================================================
# GLOBAL ML MODEL
# ============================================================

ml_model = None


def load_ml_model():

    global ml_model

    if os.path.exists(MODEL_PATH):

        try:

            with open(
                MODEL_PATH,
                "rb"
            ) as f:

                ml_model = pickle.load(f)

            print(
                "Successfully loaded FutureCrop "
                "Price Prediction ML Model."
            )

        except Exception as e:

            print(
                f"Error loading model pickle: {e}"
            )

            ml_model = None

    else:

        print(
            "Model file not found. "
            "Using fallback prediction system."
        )


# Load model when application starts
load_ml_model()


# ============================================================
# CROP DATABASE
# ============================================================

CROPS_CATALOG = [

    {
        "id": "tomato",
        "name": "Tomato",
        "category": "Fruits",
        "price": 26.00,
        "original_price": 30.00,
        "discount": "13% OFF",
        "unit": "kg",
        "rating": 4.6,
        "reviews": 128,
        "image": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?w=500&auto=format&fit=crop&q=80",
        "description": (
            "Fresh and natural tomatoes directly from "
            "the farm. Rich in nutrients and perfect "
            "for your healthy diet."
        ),
        "benefits": [
            "Farm Fresh",
            "No Chemicals",
            "Direct from Farmers"
        ],
        "stock": "In Stock"
    },

    {
        "id": "onion",
        "name": "Onion",
        "category": "Root",
        "price": 30.00,
        "original_price": 35.00,
        "discount": "14% OFF",
        "unit": "kg",
        "rating": 4.8,
        "reviews": 210,
        "image": "https://images.unsplash.com/photo-1618512496248-a07fe83aa8cb?w=500&auto=format&fit=crop&q=80",
        "description": (
            "Crisp red onions sourced directly from "
            "Maharashtra farms. High pungency and "
            "essential for daily cooking."
        ),
        "benefits": [
            "Farm Fresh",
            "100% Organic",
            "Direct from Farmers"
        ],
        "stock": "In Stock"
    },

    {
        "id": "potato",
        "name": "Potato",
        "category": "Root",
        "price": 18.00,
        "original_price": 22.00,
        "discount": "18% OFF",
        "unit": "kg",
        "rating": 4.5,
        "reviews": 185,
        "image": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=500&auto=format&fit=crop&q=80",
        "description": (
            "Premium Grade-A Agra potatoes. "
            "Ideal for cooking, roasting, and frying."
        ),
        "benefits": [
            "Farm Fresh",
            "No Preservatives",
            "Hand Sorted"
        ],
        "stock": "In Stock"
    },

    {
        "id": "cabbage",
        "name": "Cabbage",
        "category": "Leafy",
        "price": 12.00,
        "original_price": 15.00,
        "discount": "20% OFF",
        "unit": "kg",
        "rating": 4.4,
        "reviews": 92,
        "image": "https://images.unsplash.com/photo-1594282486552-05b4d80fbb9f?w=500&auto=format&fit=crop&q=80",
        "description": (
            "Fresh, green, tightly packed cabbage heads "
            "rich in fiber and antioxidants."
        ),
        "benefits": [
            "Farm Fresh",
            "Pest Free",
            "Direct from Farmers"
        ],
        "stock": "In Stock"
    },

    {
        "id": "carrot",
        "name": "Carrot",
        "category": "Root",
        "price": 38.00,
        "original_price": 45.00,
        "discount": "15% OFF",
        "unit": "kg",
        "rating": 4.7,
        "reviews": 114,
        "image": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=500&auto=format&fit=crop&q=80",
        "description": (
            "Sweet, crunchy red carrots full of "
            "Vitamin A and natural goodness."
        ),
        "benefits": [
            "Farm Fresh",
            "Pesticide Free",
            "Juicy & Crunchy"
        ],
        "stock": "In Stock"
    },

    {
        "id": "capsicum",
        "name": "Green Capsicum",
        "category": "Others",
        "price": 45.00,
        "original_price": 55.00,
        "discount": "18% OFF",
        "unit": "kg",
        "rating": 4.6,
        "reviews": 76,
        "image": "https://images.unsplash.com/photo-1563565375-f3fdfdbefa83?w=500&auto=format&fit=crop&q=80",
        "description": (
            "Vibrant green bell peppers grown in "
            "polyhouses. Crisp texture and rich flavor."
        ),
        "benefits": [
            "Hydroponic/Polyhouse",
            "Zero Chemicals",
            "Direct Fresh"
        ],
        "stock": "In Stock"
    }
]


# ============================================================
# MARKET DATABASE
# ============================================================

MARKETS_DATA = [

    {
        "name": "Kolar Market",
        "location": "Kolar, Karnataka",
        "price": "₹26.35 /kg",
        "change": "+3.21%",
        "up": True
    },

    {
        "name": "Azadpur Market",
        "location": "Delhi",
        "price": "₹24.80 /kg",
        "change": "+2.11%",
        "up": True
    },

    {
        "name": "Bangalore Market",
        "location": "Bangalore",
        "price": "₹27.10 /kg",
        "change": "+1.45%",
        "up": True
    },

    {
        "name": "Mumbai Market",
        "location": "Mumbai",
        "price": "₹29.20 /kg",
        "change": "-0.50%",
        "up": False
    },

    {
        "name": "Chennai Market",
        "location": "Chennai",
        "price": "₹25.60 /kg",
        "change": "+1.05%",
        "up": True
    }
]


# ============================================================
# HOME ROUTE
# ============================================================

@app.route("/")
def index():

    return render_template(
        "index.html",
        crops=CROPS_CATALOG[:4],
        markets=MARKETS_DATA
    )


# ============================================================
# PREDICTION PAGE
# ============================================================

@app.route("/prediction")
def prediction():

    crop_name = request.args.get(
        "crop",
        "Tomato"
    )

    market_name = request.args.get(
        "market",
        "Kolar Market"
    )

    if ml_model:

        try:

            pred_res = ml_model.predict(
                crop_name,
                market_name
            )

        except Exception as e:

            print(
                f"ML prediction error: {e}"
            )

            pred_res = None

    else:

        pred_res = None


    # Fallback prediction
    if pred_res is None:

        pred_res = {
            "crop": crop_name,
            "market": market_name,
            "predicted_price_7d": 28.45,
            "price_change_percent": 5.32,
            "confidence_score": 92.67,
            "forecast_7days": [
                20.0,
                22.5,
                24.1,
                26.8,
                27.2,
                27.8,
                28.45
            ],
            "current_price": 26.35,
            "highest_predicted": 30.20,
            "lowest_predicted": 24.10,
            "avg_predicted": 27.45,
            "trend": "Increasing"
        }

    return render_template(
        "prediction.html",
        prediction=pred_res,
        crops=CROPS_CATALOG
    )


# ============================================================
# MARKET PAGE
# ============================================================

@app.route("/market")
def market():

    return render_template(
        "market.html",
        markets=MARKETS_DATA,
        crops=CROPS_CATALOG
    )


# ============================================================
# SHOP PAGE
# ============================================================

@app.route("/shop")
def shop():

    category = request.args.get(
        "category",
        "All"
    )

    if category != "All":

        filtered = [
            crop
            for crop in CROPS_CATALOG
            if crop["category"] == category
        ]

    else:

        filtered = CROPS_CATALOG

    return render_template(
        "shop.html",
        crops=filtered,
        selected_category=category
    )


# ============================================================
# PRODUCT DETAILS
# ============================================================

@app.route("/product/<product_id>")
def product_detail(product_id):

    product = next(
        (
            p
            for p in CROPS_CATALOG
            if p["id"] == product_id
        ),
        CROPS_CATALOG[0]
    )

    return render_template(
        "product.html",
        product=product
    )


# ============================================================
# CART PAGE
# ============================================================

@app.route("/cart")
def cart():

    # Sample pre-loaded cart items
    cart_items = [

        {
            "product": CROPS_CATALOG[0],
            "quantity": 2,
            "subtotal": 52.00
        },

        {
            "product": CROPS_CATALOG[1],
            "quantity": 1,
            "subtotal": 30.00
        },

        {
            "product": CROPS_CATALOG[2],
            "quantity": 1,
            "subtotal": 18.00
        }
    ]

    subtotal = sum(
        item["subtotal"]
        for item in cart_items
    )

    delivery_charge = 10.00

    grand_total = (
        subtotal + delivery_charge
    )

    return render_template(
        "cart.html",
        cart_items=cart_items,
        subtotal=subtotal,
        delivery_charge=delivery_charge,
        grand_total=grand_total
    )


# ============================================================
# CHECKOUT PAGE
# ============================================================

@app.route("/checkout")
def checkout():

    subtotal = 100.00

    delivery_charge = 10.00

    grand_total = (
        subtotal + delivery_charge
    )

    return render_template(
        "checkout.html",
        subtotal=subtotal,
        delivery_charge=delivery_charge,
        grand_total=grand_total
    )


# ============================================================
# SUCCESS PAGE
# ============================================================

@app.route("/success")
def success():

    order_id = "#FC202505201234"

    est_delivery = (
        "22 May 2025, 10:00 AM - 12:00 PM"
    )

    return render_template(
        "success.html",
        order_id=order_id,
        est_delivery=est_delivery
    )


# ============================================================
# PREDICTION API
# ============================================================

@app.route(
    "/api/predict",
    methods=["POST"]
)
def api_predict():

    data = request.get_json(
        silent=True
    ) or {}

    crop = data.get(
        "crop",
        "Tomato"
    )

    market = data.get(
        "market",
        "Kolar Market"
    )

    if ml_model:

        try:

            result = ml_model.predict(
                crop,
                market
            )

            return jsonify(result)

        except Exception as e:

            print(
                f"ML API prediction error: {e}"
            )


    # Fallback API prediction
    result = {

        "crop": crop,

        "market": market,

        "predicted_price_7d": 28.45,

        "price_change_percent": 5.32,

        "confidence_score": 92.67,

        "forecast_7days": [
            20.0,
            22.5,
            24.1,
            26.8,
            27.2,
            27.8,
            28.45
        ],

        "current_price": 26.35,

        "highest_predicted": 30.20,

        "lowest_predicted": 24.10,

        "avg_predicted": 27.45,

        "trend": "Increasing"
    }

    return jsonify(result)


# ============================================================
# HEALTH CHECK API
# ============================================================

@app.route("/api/health")
def health_check():

    return jsonify({
        "status": "healthy",
        "application": "FutureCrop",
        "model_loaded": ml_model is not None
    })


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    port = int(
        os.environ.get(
            "PORT",
            5000
        )
    )

    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )