 
import streamlit as st

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# Navigation
st.sidebar.title("🏡 Our Staycation")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Homestay Rooms",
        "Food Menu",
        "Nearby Places",
        "Book Your Stay",
        "Contact Us"
    ]
)

# HOME PAGE
if page == "Home":

    st.title("🏡 OUR STAYCATION")
    st.subheader("Stay • Explore • Taste")

    st.write(
        "Welcome to Our Staycation! "
        "Discover beautiful homestays, "
        "delicious food and amazing places."
    )

    st.divider()

    st.header("Explore Our Services")

    st.write("🏠 Comfortable Homestay Rooms")
    st.write("🍽️ Delicious Homemade Food")
    st.write("📍 Beautiful Nearby Places")

    st.success("Your Home Away From Home ❤️")


# ROOMS PAGE
elif page == "Homestay Rooms":

    st.title("🏠 Our Homestay Rooms")

    st.write("Explore our comfortable rooms.")

    st.subheader("Standard Room")
    st.write("Comfortable room with basic facilities.")

    st.subheader("Deluxe Room")
    st.write("Enjoy a relaxing and pleasant stay.")

    st.info("Contact us for room prices and availability.")


# FOOD PAGE
elif page == "Food Menu":

    st.title("🍽️ Our Food Menu")

    st.write("Enjoy delicious homemade food.")

    st.subheader("Breakfast")
    st.write("Idli, Dosa, Upma")

    st.subheader("Lunch")
    st.write("Rice, Sambar, Vegetables")

    st.subheader("Dinner")
    st.write("Chapati, Rice and Curry")


# PLACES PAGE
elif page == "Nearby Places":

    st.title("📍 Nearby Tourist Places")

    st.write("Discover beautiful places around us.")

    st.write("🌿 Nature and Waterfalls")
    st.write("⛰️ Hills and Viewpoints")
    st.write("🏛️ Temples and Attractions")


# BOOKING PAGE
elif page == "Book Your Stay":

    st.title("📅 Book Your Stay")

    name = st.text_input("Your Name")
    phone = st.text_input("Phone Number")

    checkin = st.date_input("Check-in Date")
    checkout = st.date_input("Check-out Date")

    guests = st.number_input(
        "Number of Guests",
        min_value=1,
        max_value=20,
        value=1
    )

    if st.button("Submit Booking Request"):

        if name.strip() and phone.strip():
            st.success("Booking request form completed!")
            st.write("Name:", name)
            st.write("Guests:", guests)
            st.write("We will connect with you.")
        else:
            st.error("Please enter your name and phone number.")


# CONTACT PAGE
elif page == "Contact Us":

    st.title("📞 Contact Us")

    st.write("We would love to hear from you!")

    st.write("Contact us for room enquiries and bookings.")

    st.info("Add your actual contact details here.")

st.divider()
st.caption("© 2026 Our Staycation")
