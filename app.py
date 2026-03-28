import streamlit as st
import pickle
import numpy as np

# Model Load karein
try:
    model = pickle.load(open('car_model.pkl', 'rb'))
except:
    st.error("Pehle 'model_train.py' run karke model banayein!")

st.set_page_config(page_title="Car Price Predictor", page_icon="🚗")

st.title("🚗 Second-Hand Car Price Predictor")
st.markdown("Apni car ki details bhariye aur sahi keemat jaaniye.")

# Inputs
col1, col2 = st.columns(2)

with col1:
    year = st.number_input("Khareedne ka Saal (Year)", 2000, 2026, 2015)
    present_price = st.number_input("Showroom Price (Lakhs mein)", 0.5, 50.0, 5.0)
    kms = st.number_input("Kitne KM Chali Hai?", 0, 500000, 20000)

with col2:
    fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
    seller = st.selectbox("Seller Type", ["Dealer", "Individual"])
    trans = st.selectbox("Transmission", ["Manual", "Automatic"])
    owner = st.radio("Pehle Kitne Owners The?", [0, 1, 3])

# Prediction Logic
if st.button("Calculate Price"):
    # Encoding inputs
    f_val = 0 if fuel=="Petrol" else (1 if fuel=="Diesel" else 2)
    s_val = 0 if seller=="Dealer" else 1
    t_val = 0 if trans=="Manual" else 1
    
    features = np.array([[year, present_price, kms, f_val, s_val, t_val, owner]])
    prediction = model.predict(features)
    
    st.success(f"💰 Is car ki Estimated Selling Price: ₹{round(prediction[0], 2)} Lakhs")