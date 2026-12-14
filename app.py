import streamlit as st

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

st.title("🏡 OUR STAYCATION")

st.subheader("Stay • Explore • Taste")

st.write(
    "Welcome to Our Staycation! "
    "Discover beautiful homestays, "
    "delicious food and amazing places."
)

st.divider()

st.header("Explore Our Services")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🏠 Homestay")
    st.write("Discover comfortable rooms.")
    st.button("Explore Rooms")

with col2:
    st.subheader("🍽️ Food")
    st.write("Enjoy delicious homemade food.")
    st.button("Explore Food")

with col3:
    st.subheader("📍 Nearby Places")
    st.write("Discover nearby attractions.")
    st.button("Explore Places")

st.divider()

st.header("Welcome to Your Home Away From Home!")

st.write("Contact us for room bookings and enquiries.")

st.caption("© 2026 Our Staycation")
