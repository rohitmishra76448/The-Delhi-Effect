import streamlit as st
import pandas as pd
import joblib
from datetime import datetime
import json
import base64

# -------------------------------
# Load Make → Model mapping
# -------------------------------
with open("../data/brand_models_list.json", "r", encoding="utf-8") as f:
    make_model_dict = json.load(f)

# -------------------------------
@st.cache_data
def load_location_data():
    with open("../data/location_state_map.json", "r") as f:
        return json.load(f)

location_data = load_location_data()
# -------------------------------

# -------------------------------
# Load Model
# -------------------------------
pipe = joblib.load("../model/model.pkl")

# -------------------------------
# Streamlit Page Setup
# -------------------------------
st.set_page_config(page_title="Price Dekho", layout="wide")

st.markdown("<h1 style='text-align:center;'>🚗 Price Dekho</h1>", unsafe_allow_html=True)
st.write("Fill the details in the left panel to get an instant ML-based price prediction.")

def add_bg_from_local(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Call the function
add_bg_from_local("bg.png")

st.markdown(
    """
    <style>
    /* Dark overlay */
    .stApp::before {
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.58);  /* 🔥 very dark */
        z-index: 0;
    }

    /* Make text bright */
    h1, h2, h3, h4, h5, h6, p, label, span, div {
        color: #ffffff !important;
    }

    /* Buttons */
    button {
        background-color: #ff4b4b !important;
        color: white !important;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <style>
    .price-disclaimer {
        position: fixed;
        bottom: 12px;
        right: 18px;
        font-size: 12px;
        color: rgba(255, 255, 255, 0.6);
        z-index: 2;
        pointer-events: none;
        font-style: italic;
    }
    </style>

    <div class="price-disclaimer">
        &ast; Price may vary on the condition of the vehicle
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# INPUT SIDEBAR
# -------------------------------
st.sidebar.header("Enter Car Details")

# Required Categorical Inputs
# Make dropdown
make = st.sidebar.selectbox(
    "Make (Brand) *",
    options=sorted(make_model_dict.keys())
)

# Model dropdown (depends on Make)
model_name = st.sidebar.selectbox(
    "Model *",
    options=sorted(make_model_dict.get(make, []))
)

fuel = st.sidebar.selectbox("Fuel Type *", ["Petrol", "Diesel", "CNG", "Electric"])
transmission = st.sidebar.selectbox("Transmission *", ["Manual", "Automatic"])
owner = st.sidebar.selectbox("Owner Type *", ["First", "Second", "Third", "Fourth+"])

state = st.sidebar.selectbox(
    "State *",
    options=[""] + sorted(location_data.keys())
)

location_code = ""

if state:
    location_code = st.sidebar.selectbox(
        "Location Code *",
        options=[""] + location_data[state]
    )
else:
    st.sidebar.selectbox(
        "Location Code *",
        options=["Select State First"],
        disabled=True
    )

title_detail = st.sidebar.text_input("Listing Title (optional)")

is_ncr = st.sidebar.toggle(
    "Is this car from Delhi NCR?",
    value=False
)
is_ncr = int(is_ncr)

# Required Numeric Inputs
year = st.sidebar.number_input("Manufacturing Year *", min_value=1980, max_value=datetime.now().year, value=2018)
kilometers = st.sidebar.number_input("Kilometers Driven *", min_value=0, value=50000)

if not state or not location_code:
    st.error("❌ Please select both State and Location Code")
    st.stop()

# -------------------------------
# Feature Engineering (MATCHING YOUR NOTEBOOK)
# -------------------------------
def create_feature_dataframe():
    current_year = datetime.now().year
    car_age = current_year - year

    # Max legal age rules (FROM YOUR NOTEBOOK)
    if fuel.lower() == "diesel":
        max_legal_age = 10
    else:
        max_legal_age = 15

    years_until_ban = max_legal_age - car_age
    is_nearing_ban = 1 if years_until_ban <= 2 else 0

    df_input = pd.DataFrame([{
        "Make": make,
        "Model": model_name,
        "Year": year,
        "Kilometer": kilometers,
        "Fuel_Type": fuel,
        "Transmission": transmission,
        "Location_Code": location_code,
        "Owner_Type": owner,
        "Title_Detail": title_detail,
        "State": state,
        "Is_Delhi_NCR": is_ncr,

        # ENGINEERED FEATURES
        "Car_Age": car_age,
        "Max_Legal_Age": max_legal_age,
        "Years_Until_Ban": years_until_ban,
        "Is_Nearing_Ban": is_nearing_ban
    }])

    return df_input


# -------------------------------
# PREDICTION LOGIC
# -------------------------------
if st.sidebar.button("Predict Price", type="primary", use_container_width=True):

    if not model_name.strip():
        st.error("❌ Please enter the car model")
        st.stop()

    if not state or not location_code:
        st.error("❌ Please select both State and Location Code")
        st.stop()

    df_input = create_feature_dataframe()

    try:
        predicted_price = pipe.predict(df_input)[0]
        predicted_price_lakhs = predicted_price / 100000
    except Exception as e:
        st.error("⚠️ Prediction failed. Check input format.")
        st.exception(e)
        st.stop()

    # -------------------------------
    # DISPLAY OUTPUT
    # -------------------------------
    st.success("Prediction Successful!")

    # Determine if the car has crossed legal age
    if is_ncr == 1 and df_input["Car_Age"].iloc[0] > df_input["Max_Legal_Age"].iloc[0]:

        # SCRAP MESSAGE (DELHI NCR ONLY)
        st.markdown("""
            <style>
            .scrap-block {
                background: #ffdddd;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                color: #990000;
                font-weight: bold;
                border: 2px solid #ff9999;
            }

            @media (prefers-color-scheme: dark) {
                .scrap-block {
                    background: #3a0000 !important;
                    color: #ffcccc !important;
                    border: 1px solid #662222;
                }
            }
            </style>

            <div class='scrap-block'>
                <h2>🚫 This car is SCRAP (Delhi NCR)</h2>
                <h4>It has exceeded its legal lifespan.</h4>
            </div>
        """, unsafe_allow_html=True)

    else:
        # NORMAL PREDICTION BLOCK (ALL OTHER CASES)
        st.markdown(f"""
            <style>
            .price-block {{
                background: #eef2ff;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                color: #1a1a1a;
            }}

            @media (prefers-color-scheme: dark) {{
                .price-block {{
                    background: #2a2a2a !important;
                    color: #ffffff !important;
                    border: 1px solid #444;
                }}
            }}
            </style>

            <div class='price-block'>
                <h2>Predicted Price: ₹{predicted_price:,.0f}</h2>
                <h4>({predicted_price_lakhs:.2f} Lakhs)</h4>
            </div>
        """, unsafe_allow_html=True)

    st.subheader("Car Summary")
    st.write(df_input)

else:
    st.info("👈 Enter details in the sidebar and click **Predict Price**")
