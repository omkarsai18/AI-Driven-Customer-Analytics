import streamlit as st

st.title("Purchase Prediction")

income = st.number_input(
    "Annual Income"
)

spending = st.number_input(
    "Spending Score"
)

if st.button("Predict"):

    if spending > 70:
        st.success(
            "High Purchase Probability"
        )

    elif spending > 40:
        st.warning(
            "Medium Purchase Probability"
        )

    else:
        st.error(
            "Low Purchase Probability"
        )