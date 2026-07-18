import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# -----------------------------------
# Load Model
# -----------------------------------
BASE_DIR = Path.cwd()

MODEL_PATH = BASE_DIR / "models" / "house_price_model_v2.pkl"

model = joblib.load(MODEL_PATH)
feature_importance = pd.DataFrame({
    "Feature": [
        "OverallQual",
        "GrLivArea",
        "2ndFlrSF",
        "TotalBsmtSF",
        "BsmtFinSF1",
        "1stFlrSF",
        "LotArea",
        "GarageArea",
        "GarageCars",
        "YearBuilt"
    ],
    "Importance": model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)


# -----------------------------------
# Sidebar
# -----------------------------------
st.sidebar.title("🏠 About")

st.sidebar.write("""
This application predicts house prices using a
**Random Forest Regressor** trained on the
Ames Housing Dataset.
""")

st.sidebar.markdown("---")

st.sidebar.subheader("👨‍💻 Developer")
st.sidebar.success("Lohith")

# -----------------------------------
# Title
# -----------------------------------
st.title("🏠 House Price Prediction")

st.write(
    "Predict the selling price of a house by entering the details below."
)

st.info("""
### 🤖 Model Information

- **Algorithm:** Random Forest Regressor
- **Features:** 10 Most Important Features
- **R² Score:** **0.8908**
""")

# -----------------------------------
# Input Section
# -----------------------------------
st.header("🏠 Enter House Details")

col1, col2 = st.columns(2)

with col1:

    overall_qual = st.slider(
        "Overall Quality",
        1,
        10,
        5
    )

    gr_liv_area = st.number_input(
        "Ground Living Area (sq ft)",
        min_value=100,
        value=1500
    )

    second_flr_sf = st.number_input(
        "Second Floor Area (sq ft)",
        min_value=0,
        value=0
    )

    total_bsmt_sf = st.number_input(
        "Total Basement Area (sq ft)",
        min_value=0,
        value=800
    )

    year_built = st.number_input(
        "Year Built",
        min_value=1800,
        max_value=2026,
        value=2000
    )

with col2:

    bsmt_fin_sf1 = st.number_input(
        "Finished Basement Area (sq ft)",
        min_value=0,
        value=400
    )

    first_flr_sf = st.number_input(
        "First Floor Area (sq ft)",
        min_value=200,
        value=1000
    )

    lot_area = st.number_input(
        "Lot Area (sq ft)",
        min_value=1000,
        value=8000
    )

    garage_area = st.number_input(
        "Garage Area (sq ft)",
        min_value=0,
        value=500
    )

    garage_cars = st.slider(
        "Garage Capacity (Cars)",
        0,
        5,
        2
    )

# -----------------------------------
# Validation
# -----------------------------------
if gr_liv_area <= 0:
    st.error("Ground Living Area must be greater than 0.")
    st.stop()

# -----------------------------------
# Prediction Button
# -----------------------------------
st.markdown("###")

if st.button("🔍 Predict House Price", use_container_width=True):

    input_data = pd.DataFrame({
        "OverallQual": [overall_qual],
        "GrLivArea": [gr_liv_area],
        "2ndFlrSF": [second_flr_sf],
        "TotalBsmtSF": [total_bsmt_sf],
        "BsmtFinSF1": [bsmt_fin_sf1],
        "1stFlrSF": [first_flr_sf],
        "LotArea": [lot_area],
        "GarageArea": [garage_area],
        "GarageCars": [garage_cars],
        "YearBuilt": [year_built]
        })

    prediction = model.predict(input_data)[0]

    # Approximate USD to INR conversion
    usd_to_inr = 86

    prediction_inr = prediction * usd_to_inr

    st.markdown("---")

    st.subheader("📈 Prediction Result")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="🏠 Estimated Price (USD)",
            value=f"${prediction:,.2f}"
        )

    with col2:
        st.metric(
            label="🇮🇳 Estimated Price (INR)",
            value=f"₹{prediction_inr:,.0f}"
        )

        with st.expander("📋 View Input Data"):
            st.dataframe(input_data, use_container_width=True)

st.markdown("---")

st.subheader("📊 Feature Importance")

chart_data = feature_importance.set_index("Feature")

st.bar_chart(chart_data)


# -----------------------------------
# Footer
# -----------------------------------
st.markdown("---")

st.caption(
    "Developed by Lohith | Machine Learning Project | Random Forest Regression"
)