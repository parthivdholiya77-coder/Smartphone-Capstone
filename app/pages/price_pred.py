import streamlit as st
import numpy as np
import pandas as pd
import pickle
from feature_engineering import FeatureEngineer
from pathlib import Path

# load model
model_path = Path(__file__).resolve().parents[2] / "model" / "pipe.pkl"

with open(model_path, "rb") as f:
    pipe = pickle.load(f)

st.title("Smartphone Price Predictor")

st.write("Enter smartphone specifications")

brand_name = st.selectbox("Brand",['apple',
 'infinix',
 'iqoo',
 'motorola',
 'oneplus',
 'oppo',
 'other',
 'poco',
 'realme',
 'samsung',
 'tecno',
 'vivo',
 'xiaomi'])

processor_brand = st.selectbox("Processor Brand",['bionic', 'dimensity', 'exynos', 'helio', 'other', 'snapdragon', 'unisoc'])

internal_memory = st.selectbox("Internal Memory (GB)",[32, 64, 128, 256, 512, 1024])

ram_capacity = st.selectbox("RAM (GB)",[2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0, 20.0, 24.0])

screen_size = st.number_input("Screen Size",4.0,10.2,4.0)

refresh_rate = st.selectbox("Refresh Rate",[60, 90, 120, 144, 165, 185])

resolution = st.text_input("Resolution (Example: 1080 x 2400)", "1080 x 2400")

battery_capacity = st.number_input("Battery Capacity (mAh)",4000,7050,5000)

fast_charging = st.number_input("Fast Charging (W)",0,150,0)

processor_speed = st.number_input("Processor Speed (GHz)",1.0,5.0,1.5)

num_cores = st.selectbox("CPU Cores",[4, 6, 8, 9, 10])

num_rear_cameras = st.selectbox("Rear Cameras",[1,2,3,4])

num_front_cameras = st.selectbox("Front Cameras",[1,2])

primary_camera_rear = st.number_input("Rear Camera MP",5,200,50)

primary_camera_front = st.number_input("Front Camera MP",2,60,10)

os = st.selectbox("Operating System", ["android", "ios", "harmonyos"])

rating = st.number_input("Rating", min_value=0, max_value=100, value=80)

# Boolean features
has_5g = st.selectbox("5G", ["No", "Yes"])
has_nfc = st.selectbox("NFC", ["No", "Yes"])
has_ir_blaster = st.selectbox("IR Blaster", ["No", "Yes"])
foldable_display = st.selectbox("Foldable", ["No", "Yes"])
dual_display = st.selectbox("Dual Display", ["No", "Yes"])
extended_memory_available = st.selectbox("Expandable Storage", ["No", "Yes"])

# convert Yes/No → 1/0
bool_map = {"No":0,"Yes":1}

input_data = pd.DataFrame({
    "brand_name":[brand_name],
    'rating':[rating],
    "processor_brand":[processor_brand],
    "internal_memory":[internal_memory],
    'os':[os],
    "ram_capacity":[ram_capacity],
    "screen_size":[screen_size],
    "refresh_rate":[refresh_rate],
    "resolution":[resolution],
    "battery_capacity":[battery_capacity],
    "fast_charging":[fast_charging],
    "processor_speed":[processor_speed],
    "num_cores":[num_cores],
    "num_rear_cameras":[num_rear_cameras],
    "num_front_cameras":[num_front_cameras],
    "primary_camera_rear":[primary_camera_rear],
    "primary_camera_front":[primary_camera_front],
    "has_5g":[bool_map[has_5g]],
    "has_nfc":[bool_map[has_nfc]],
    "has_ir_blaster":[bool_map[has_ir_blaster]],
    "foldable_display":[bool_map[foldable_display]],
    "dual_display":[bool_map[dual_display]],
    "extended_memory_available":[bool_map[extended_memory_available]],
    "model":["test"],
    "link":["test"]
})

if st.button("Predict Price"):

    prediction = model.predict(input_data)[0]

    # reverse log transform
    prediction = np.exp(prediction)

    low = int(round(prediction) - 1191)
    high = int(round(prediction) + 1191)

    st.success(f"Estimated Smartphone Price Range: ₹{low} - ₹{high}")