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
st.set_page_config(page_title="Price Dekho", layout="wide", initial_sidebar_state="expanded")

# ---------- FULL RESET OF MARGINS & PADDING ----------
reset_margin_style = """
<style>
    /* Reset body and html margins/paddings */
    html, body, .stApp {
        margin: 0 !important;
        padding: 0 !important;
    }
    /* Remove any top padding from the main block */
    .block-container {
        padding-top: 0 !important;
        padding-bottom: 0 !important;
    }
    /* Sidebar – ensure no top space */
    section[data-testid="stSidebar"] {
        top: 0 !important;
        margin-top: 0 !important;
    }
    /* Remove gap from header if still visible */
    header {
        display: none !important;
    }
</style>
"""
st.markdown(reset_margin_style, unsafe_allow_html=True)

# Hide Streamlit's header, Deploy button, footer, and fix all top gaps
hide_st_style = """
    <style>
    #MainMenu {visibility: hidden !important;}
    header {visibility: hidden !important; height: 0 !important;}
    [data-testid="stToolbar"] {visibility: hidden !important; height: 0 !important;}
    .stDeployButton {display: none !important;}
    footer {visibility: hidden !important; height: 0 !important;}

    /* Nuclear option: kill ALL top spacing in sidebar across every wrapper layer */
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] > div,
    [data-testid="stSidebar"] > div:first-child,
    [data-testid="stSidebar"] > div > div,
    [data-testid="stSidebar"] > div > div:first-child,
    [data-testid="stSidebarContent"],
    [data-testid="stSidebarUserContent"] {
        padding-top: 0 !important;
        margin-top: 0 !important;
        gap: 0 !important;
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 0 !important;
    }

    /* Disable and hide sidebar collapse/expand buttons */
    [data-testid="collapsedControl"] {display: none !important;}
    [data-testid="stSidebarCollapseButton"] {display: none !important;}
    </style>
"""
st.markdown(hide_st_style, unsafe_allow_html=True)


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

add_bg_from_local("bg.png")

# Dark overlay + full UI polish
st.markdown(
    """
    <style>
    /* Dark overlay over background image */
    .stApp::before {
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.62);
        z-index: 0;
    }

    /* Global text color */
    h1, h2, h3, h4, h5, h6, p, label, span, div {
        color: #ffffff !important;
    }

    /* Styled info box */
    [data-testid="stInfo"] {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 12px !important;
        backdrop-filter: blur(6px);
    }

    /* Success box */
    [data-testid="stSuccess"] {
        background: rgba(16, 185, 129, 0.15) !important;
        border: 1px solid rgba(16, 185, 129, 0.4) !important;
        border-radius: 12px !important;
    }

    /* Error / alert box */
    [data-testid="stAlert"] {
        border-radius: 12px !important;
    }

    /* Dataframe table */
    [data-testid="stDataFrame"] {
        background: rgba(255,255,255,0.06) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255,255,255,0.12) !important;
        overflow: hidden;
    }

    /* Buttons */
    button {
        background: linear-gradient(135deg, #e63946, #c1121f) !important;
        color: white !important;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Disclaimer footer
st.markdown(
    """
    <style>
    .price-disclaimer {
        position: fixed;
        bottom: 12px;
        right: 18px;
        font-size: 12px;
        color: rgba(255, 255, 255, 0.5);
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

# Hero heading
st.markdown("""
    <div style='text-align:center; padding: 2.5rem 0 0.75rem;'>
        <h1 style='
            margin-bottom: 0.25rem;
            font-size: 3rem !important;
            font-weight: 800 !important;
            letter-spacing: -0.5px !important;
            text-shadow: 0 2px 24px rgba(0,0,0,0.5) !important;
        '>🚗 Price Dekho</h1>
        <p style='
            font-size: 1.05rem;
            color: rgba(255,255,255,0.55) !important;
            letter-spacing: 0.5px;
            margin: 0;
        '>
            ML-powered used car price estimator for India
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <p style='
        text-align: center;
        font-size: 0.9rem;
        color: rgba(255,255,255,0.45) !important;
        padding-bottom: 1rem;
    '>
        Fill the details in the left panel to get an instant price prediction.
    </p>
""", unsafe_allow_html=True)


# -------------------------------
# INPUT SIDEBAR
# -------------------------------
st.sidebar.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Sidebar base ── */
[data-testid="stSidebar"] {
    font-family: 'Inter', sans-serif;
    background: linear-gradient(170deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%) !important;
    border-right: 1px solid rgba(255,255,255,0.07);
}

/* ── Banner header block ── */
.sidebar-banner {
    background: linear-gradient(135deg, #e63946 0%, #c1121f 100%);
    margin: 0 -1rem 1.5rem -1rem;
    padding: 1.6rem 1.2rem 1.3rem;
    text-align: center;
    box-shadow: 0 4px 20px rgba(230,57,70,0.4);
}
.sidebar-banner h2 {
    margin: 0 0 3px;
    font-size: 1.55rem;
    font-weight: 700;
    color: #ffffff !important;
    letter-spacing: 0.5px;
}
.sidebar-banner p {
    margin: 0;
    font-size: 0.72rem;
    color: rgba(255,255,255,0.72) !important;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

/* ── Section sub-headers ── */
.sidebar-section-title {
    font-size: 0.63rem;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.32) !important;
    margin: 1.3rem 0 0.4rem;
    padding-bottom: 0.35rem;
    border-bottom: 1px solid rgba(255,255,255,0.07);
}

/* ── All sidebar labels ── */
[data-testid="stSidebar"] label {
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    color: rgba(255,255,255,0.82) !important;
    letter-spacing: 0.3px;
}

/* ── Selectbox & input wrappers ── */
[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="input"] > div,
[data-testid="stSidebar"] input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div:hover,
[data-testid="stSidebar"] input:hover {
    border-color: rgba(230,57,70,0.6) !important;
    box-shadow: 0 0 0 3px rgba(230,57,70,0.12) !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div:focus-within,
[data-testid="stSidebar"] input:focus {
    border-color: #e63946 !important;
    box-shadow: 0 0 0 3px rgba(230,57,70,0.25) !important;
    outline: none !important;
}

/* ── Dropdown text and placeholder ── */
[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: rgba(255,255,255,0.9) !important;
}

/* ── Selectbox cursor fix ── */
[data-testid="stSidebar"] [data-baseweb="select"],
[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="select"] input {
    cursor: pointer !important;
    caret-color: transparent !important;
    user-select: none !important;
}

/* ── Number inputs ── */
[data-testid="stSidebar"] [data-testid="stNumberInput"] input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
    color: #fff !important;
}
[data-testid="stSidebar"] [data-testid="stNumberInput"] button {
    background: rgba(230,57,70,0.15) !important;
    border: 1px solid rgba(230,57,70,0.3) !important;
    color: #e63946 !important;
    border-radius: 8px !important;
    transition: background 0.2s ease !important;
}
[data-testid="stSidebar"] [data-testid="stNumberInput"] button:hover {
    background: rgba(230,57,70,0.35) !important;
}

/* ── Toggle switch ── */
[data-testid="stSidebar"] [data-testid="stToggle"] {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px;
    padding: 0.5rem 0.8rem;
}

/* ── Predict button ── */
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #e63946, #c1121f) !important;
    border: none !important;
    border-radius: 12px !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px;
    padding: 0.75rem !important;
    margin-top: 0.6rem;
    box-shadow: 0 4px 15px rgba(230,57,70,0.4) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(230,57,70,0.6) !important;
}
</style>

<div class="sidebar-banner">
    <h2>🚗 Price Dekho</h2>
    <p>ML-Powered Car Price Estimator</p>
</div>

<div class="sidebar-section-title">🚘 Car Identity</div>
""", unsafe_allow_html=True)

# Make dropdown
make = st.sidebar.selectbox(
    "Make (Brand) *",
    options=sorted(make_model_dict.keys()),
    index=None,
    placeholder="Choose Make..."
)

# Model dropdown (depends on Make)
if make:
    model_name = st.sidebar.selectbox(
        "Model *",
        options=sorted(make_model_dict.get(make, [])),
        index=None,
        placeholder="Choose Model..."
    )
else:
    model_name = st.sidebar.selectbox(
        "Model *",
        options=[],
        index=None,
        placeholder="Select Make First...",
        disabled=True
    )

st.sidebar.markdown('<div class="sidebar-section-title">⛽ Specifications</div>', unsafe_allow_html=True)

fuel = st.sidebar.selectbox("Fuel Type *", ["Petrol", "Diesel", "CNG", "Electric"], index=None, placeholder="Choose Fuel...")
transmission = st.sidebar.selectbox("Transmission *", ["Manual", "Automatic"], index=None, placeholder="Choose Transmission...")
owner = st.sidebar.selectbox("Owner Type *", ["First", "Second", "Third", "Fourth+"], index=None, placeholder="Choose Owner...")

st.sidebar.markdown('<div class="sidebar-section-title">📍 Location</div>', unsafe_allow_html=True)

state = st.sidebar.selectbox(
    "State *",
    options=sorted(location_data.keys()),
    index=None,
    placeholder="Choose State..."
)

location_code = None

if state:
    location_code = st.sidebar.selectbox(
        "Location Code *",
        options=location_data[state],
        index=None,
        placeholder="Choose Location..."
    )
else:
    st.sidebar.selectbox(
        "Location Code *",
        options=[],
        index=None,
        placeholder="Select State First...",
        disabled=True
    )

st.sidebar.markdown('<div class="sidebar-section-title">📋 Additional Info</div>', unsafe_allow_html=True)

title_detail = st.sidebar.text_input("Listing Title (optional)")

is_ncr = st.sidebar.toggle(
    "Is this car from Delhi NCR?",
    value=False
)
is_ncr = int(is_ncr)

st.sidebar.markdown('<div class="sidebar-section-title">📅 Usage Details</div>', unsafe_allow_html=True)

year = st.sidebar.number_input("Manufacturing Year *", min_value=1980, max_value=datetime.now().year, value=2018)
kilometers = st.sidebar.number_input("Kilometers Driven *", min_value=0, value=50000)


# -------------------------------
# Feature Engineering
# -------------------------------
def create_feature_dataframe():
    current_year = datetime.now().year
    car_age = current_year - year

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
        "Car_Age": car_age,
        "Max_Legal_Age": max_legal_age,
        "Years_Until_Ban": years_until_ban,
        "Is_Nearing_Ban": is_nearing_ban
    }])

    return df_input


# -------------------------------
# PREDICTION LOGIC
# -------------------------------
if st.sidebar.button("🔍 Predict Price", type="primary", use_container_width=True):

    if not make or not model_name:
        st.error("❌ Please select both Make and Model.")
        st.stop()

    if not fuel or not transmission or not owner:
        st.error("❌ Please select Fuel Type, Transmission, and Owner Type.")
        st.stop()

    if not state or not location_code:
        st.error("❌ Please select both State and Location Code.")
        st.stop()

    df_input = create_feature_dataframe()

    try:
        predicted_price = pipe.predict(df_input)[0]
        predicted_price_lakhs = predicted_price / 100000
    except Exception as e:
        st.error("⚠️ Prediction failed. Please check input values.")
        st.exception(e)
        st.stop()

    # -------------------------------
    # DISPLAY OUTPUT
    # -------------------------------
    st.success("✅ Prediction complete!")

    if is_ncr == 1 and df_input["Car_Age"].iloc[0] > df_input["Max_Legal_Age"].iloc[0]:

        # SCRAP BLOCK (Delhi NCR only)
        st.markdown("""
            <div style='
                background: rgba(220, 38, 38, 0.15);
                border: 1px solid rgba(220, 38, 38, 0.45);
                border-radius: 16px;
                padding: 32px 24px;
                text-align: center;
                margin: 1rem 0 1.5rem;
            '>
                <div style='font-size: 2.8rem; margin-bottom: 10px;'>🚫</div>
                <h2 style='
                    margin: 0 0 8px;
                    font-size: 1.5rem !important;
                    font-weight: 700 !important;
                    color: #fca5a5 !important;
                '>Scrap Vehicle — Delhi NCR</h2>
                <p style='
                    margin: 0;
                    font-size: 0.9rem;
                    color: rgba(255,255,255,0.5) !important;
                    line-height: 1.6;
                '>
                    This vehicle has exceeded its legally permitted lifespan<br>
                    and cannot be operated on Delhi NCR roads.
                </p>
            </div>
        """, unsafe_allow_html=True)

    else:
        # NORMAL PREDICTION BLOCK
        # Determine ban warning badge
        years_until_ban = df_input["Years_Until_Ban"].iloc[0]
        is_nearing = df_input["Is_Nearing_Ban"].iloc[0]

        ban_badge = ""
        if is_ncr == 1 and is_nearing:
            ban_badge = f"""
                <div style='
                    display: inline-block;
                    margin-top: 12px;
                    background: rgba(251, 191, 36, 0.18);
                    border: 1px solid rgba(251, 191, 36, 0.45);
                    border-radius: 20px;
                    padding: 4px 14px;
                    font-size: 0.73rem;
                    color: #fcd34d !important;
                    letter-spacing: 0.4px;
                '>
                    ⚠️ Nearing ban — {years_until_ban} year(s) remaining
                </div>
            """

        # HTML for the main price card – using an f-string to inject variables
        price_card = f"""
            <div style='
                background: rgba(255,255,255,0.06);
                border: 1px solid rgba(255,255,255,0.13);
                border-radius: 16px;
                padding: 36px 24px 28px;
                text-align: center;
                margin: 1rem 0 0.5rem;
            '>
                <p style='
                    margin: 0 0 6px;
                    font-size: 0.7rem;
                    letter-spacing: 2.5px;
                    text-transform: uppercase;
                    color: rgba(255,255,255,0.38) !important;
                '>Estimated Market Price</p>

                <h2 style='
                    margin: 0;
                    font-size: 2.8rem !important;
                    font-weight: 800 !important;
                    color: #ffffff !important;
                    letter-spacing: -0.5px;
                '>&#8377;{predicted_price:,.0f}</h2>

                <p style='
                    margin: 6px 0 0;
                    font-size: 1.05rem;
                    color: rgba(255,255,255,0.45) !important;
                '>{predicted_price_lakhs:.2f} Lakhs</p>

                <div style='margin-top: 18px; display: flex; justify-content: center; gap: 8px; flex-wrap: wrap;'>
                    <span style='
                        background: rgba(230,57,70,0.18);
                        border: 1px solid rgba(230,57,70,0.4);
                        border-radius: 20px;
                        padding: 4px 14px;
                        font-size: 0.73rem;
                        color: #f87171 !important;
                        letter-spacing: 0.4px;
                    '>{make} {model_name}</span>

                    <span style='
                        background: rgba(255,255,255,0.08);
                        border: 1px solid rgba(255,255,255,0.15);
                        border-radius: 20px;
                        padding: 4px 14px;
                        font-size: 0.73rem;
                        color: rgba(255,255,255,0.6) !important;
                        letter-spacing: 0.4px;
                    '>{year} &middot; {fuel} &middot; {transmission}</span>

                    <span style='
                        background: rgba(255,255,255,0.08);
                        border: 1px solid rgba(255,255,255,0.15);
                        border-radius: 20px;
                        padding: 4px 14px;
                        font-size: 0.73rem;
                        color: rgba(255,255,255,0.6) !important;
                        letter-spacing: 0.4px;
                    '>{owner} Owner &middot; {kilometers:,} km</span>
                </div>
            </div>
        """
        # Use st.html() to guarantee raw HTML rendering
        st.html(price_card)

        if ban_badge:
            st.html(ban_badge)

         # --------------------------------------------------------
    # UNIFIED INPUT SUMMARY (Improved) – using st.html()
    # --------------------------------------------------------
    st.markdown("""
        <div style='margin-top: 2rem;'>
            <p style='
                font-size: 0.63rem;
                letter-spacing: 2px;
                text-transform: uppercase;
                color: rgba(255,255,255,0.3) !important;
                margin-bottom: 0.8rem;
            '>Input Summary</p>
        </div>
    """, unsafe_allow_html=True)

    # Retrieve engineered values
    car_age = df_input["Car_Age"].iloc[0]
    max_legal_age = df_input["Max_Legal_Age"].iloc[0]
    years_until_ban = df_input["Years_Until_Ban"].iloc[0]
    is_nearing_ban = df_input["Is_Nearing_Ban"].iloc[0]

    # Ban badge (only if Delhi NCR and nearing ban)
    ban_badge_summary = ""
    if is_ncr == 1 and is_nearing_ban:
        ban_badge_summary = f"""
            <div style='
                background: rgba(251, 191, 36, 0.12);
                border-left: 3px solid #fbbf24;
                border-radius: 8px;
                padding: 8px 12px;
                margin-top: 12px;
                font-size: 0.8rem;
                color: #fcd34d;
            '>
                ⚠️ This vehicle is nearing its legal lifespan in Delhi NCR — {years_until_ban} year(s) remaining.
            </div>
        """
    elif is_ncr == 1 and car_age > max_legal_age:
        ban_badge_summary = """
            <div style='
                background: rgba(220, 38, 38, 0.12);
                border-left: 3px solid #dc2626;
                border-radius: 8px;
                padding: 8px 12px;
                margin-top: 12px;
                font-size: 0.8rem;
                color: #fca5a5;
            '>
                🚫 This vehicle has exceeded its legal lifespan and cannot be operated in Delhi NCR.
            </div>
        """

    # Build the summary HTML
    summary_html = f"""
    <div style='
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(4px);
    '>
        <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1.2rem;'>
            
            <!-- Car Identity -->
            <div style='border-left: 2px solid #e63946; padding-left: 12px;'>
                <div style='font-size: 0.7rem; color: rgba(255,255,255,0.5); letter-spacing: 1px;'>🚘 MAKE & MODEL</div>
                <div style='font-size: 1.05rem; font-weight: 600;'>{make} {model_name}</div>
                <div style='font-size: 0.85rem; color: rgba(255,255,255,0.6); margin-top: 4px;'>
                    {year} &nbsp;·&nbsp; {car_age} years old
                </div>
            </div>

            <!-- Technical -->
            <div>
                <div style='font-size: 0.7rem; color: rgba(255,255,255,0.5); letter-spacing: 1px;'>⚙️ TECHNICAL</div>
                <div style='font-size: 0.9rem; font-weight: 500;'>{fuel} · {transmission}</div>
                <div style='font-size: 0.85rem; color: rgba(255,255,255,0.6); margin-top: 4px;'>
                    {kilometers:,} km &nbsp;·&nbsp; {owner} owner
                </div>
            </div>

            <!-- Location -->
            <div>
                <div style='font-size: 0.7rem; color: rgba(255,255,255,0.5); letter-spacing: 1px;'>📍 LOCATION</div>
                <div style='font-size: 0.9rem; font-weight: 500;'>{state}</div>
                <div style='font-size: 0.85rem; color: rgba(255,255,255,0.6); margin-top: 4px;'>
                    Code {location_code} · {'Delhi NCR' if is_ncr else 'Not Delhi NCR'}
                </div>
            </div>

            <!-- Compliance (only relevant for Delhi NCR) -->
            <div>
                <div style='font-size: 0.7rem; color: rgba(255,255,255,0.5); letter-spacing: 1px;'>📜 COMPLIANCE</div>
                <div style='font-size: 0.9rem; font-weight: 500;'>
                    Max legal age: {max_legal_age} years
                </div>
                <div style='font-size: 0.85rem; color: rgba(255,255,255,0.6); margin-top: 4px;'>
                    {'Remaining: ' + str(years_until_ban) + ' years' if is_ncr else 'N/A (outside NCR)'}
                </div>
            </div>
        </div>

        <!-- Ban warning (if applicable) -->
        {ban_badge_summary}
    </div>
    """
    st.html(summary_html)  # <-- Use st.html() to guarantee rendering

else:
    # Empty state
    st.markdown("""
        <div style='
            text-align: center;
            margin-top: 4rem;
            padding: 3rem 2rem;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.09);
            border-radius: 16px;
            max-width: 480px;
            margin-left: auto;
            margin-right: auto;
        '>
            <div style='font-size: 2.5rem; margin-bottom: 14px;'>👈</div>
            <h3 style='margin: 0 0 8px; font-size: 1.1rem !important; font-weight: 600 !important; color: rgba(255,255,255,0.85) !important;'>
                Ready to estimate
            </h3>
            <p style='margin: 0; font-size: 0.88rem; color: rgba(255,255,255,0.4) !important; line-height: 1.6;'>
                Fill in the car details in the left panel<br>and click <strong style='color: #e63946 !important;'>Predict Price</strong> to get started.
            </p>
        </div>
    """, unsafe_allow_html=True)