import streamlit as st

st.title("Recommendations")

cluster = st.selectbox(
    "Cluster",
    [0,1,2,3]
)

if cluster == 0:
    st.success(
        "Premium Offers"
    )

elif cluster == 1:
    st.success(
        "Discount Campaigns"
    )

elif cluster == 2:
    st.success(
        "Loyalty Programs"
    )

else:
    st.success(
        "Awareness Campaigns"
    )