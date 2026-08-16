# 🚗 The Delhi Effect — Used Car Price Prediction

**A machine learning project that measures how Delhi-NCR's vehicle age ban distorts the used car market — and deploys the resulting price model as a live Streamlit app.**

## The Problem

Delhi-NCR enforces a hard legal cutoff on vehicle age: diesel vehicles are deregistered after **10 years**, petrol vehicles after **15**. As a car approaches that cutoff, its resale value should, in theory, collapse — no buyer wants a car they can't legally drive for long. This project asks: **does the data actually show that effect, and can we build a pricing model that accounts for it?**

That question is where the project gets its name — *The Delhi Effect* — and it's the difference between a generic "predict car price" notebook and one with an actual hypothesis behind it.

## What's in this repo

- **EDA** that isolates diesel vehicles nearing the 10-year ban and visualizes the price drop-off as `Car_Age` approaches `Max_Legal_Age`
- **Feature engineering** specific to the ban: `Years_Until_Ban`, `Is_Nearing_Ban`, `Is_Delhi_NCR`, alongside standard listing features (Make, Model, Year, Kilometer, Fuel Type, Transmission, Owner Type, Location)
- **Model comparison** across Linear Regression, Random Forest, and XGBoost
- **A leakage check** — location and Delhi-NCR flags were tested both in and out of the feature set, to confirm the model isn't just learning "which city has expensive cars" instead of the ban effect itself
- **A deployed Streamlit app** ("Price Dekho") where a user fills in car details and gets an instant price estimate

## Results

Three models were trained and evaluated on a held-out test set:

| Model              | MAE (₹)   | RMSE (₹)  | R²    |
|---------------------|-----------|-----------|-------|
| Linear Regression    | 181,271   | 292,770   | 0.694 |
| Random Forest         | 101,575   | 220,820   | 0.826 |
| **XGBoost**            | **117,366** | **202,612** | **0.854** |

XGBoost was selected as the final model based on R² and RMSE. A follow-up check — training with vs. without location-based features — showed R² held essentially steady (0.8536 → 0.8530), confirming the model's performance comes from genuine price-driving features rather than location leakage. 5-fold cross-validation confirmed the result was stable (R² = 0.855 ± 0.017).

## Tech Stack

- **Modeling:** scikit-learn, XGBoost, pandas, NumPy
- **App:** Streamlit
- **Visualization:** Matplotlib, Seaborn

## Repo Structure
The-Delhi-Effect/
├── app/                # Streamlit app ("Price Dekho")
│   ├── app.py
│   └── bg.png
├── data/                # Feature reference data + cleaned dataset
│   ├── brand_models_list.json
│   ├── location_state_map.json
│   └── cleaned_data.xlsx
├── model/               # Trained pipeline (preprocessing + XGBoost)
│   └── model.pkl
└── notebook/            # Full EDA, feature engineering, and modeling workflow
    └── capstone_final.ipynb

## Running Locally

```bash
git clone https://github.com/rohitmishra76448/The-Delhi-Effect.git
cd The-Delhi-Effect
pip install -r requirements.txt
cd app
streamlit run app.py
```
