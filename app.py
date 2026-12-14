
import streamlit as st

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# Store the current page
if "page" not in st.session_state:
    st.session_state.page = "Home"

def go_to(page):
    st.session_state.page = page


# ---------------- HOME PAGE ----------------

if st.session_state.page == "Home":

    st.title("🏡 OUR STAYCATION")
    st.subheader("Stay • Explore • Taste")

    st.write(
        "Discover comfortable homestays, "
        "delicious food and beautiful destinations."
    )

    st.image(
        "https://images.unsplash.com/photo-1449158743715-0a90ebb6d2d8",
        caption="Welcome to Our Staycation",
        use_container_width=True
    )

    st.divider()
    st.header("Explore Our Services")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1611892440504-42a792e24d32",
            use_container_width=True
        )
        st.subheader("🏠 Homestay Rooms")
        st.write("Find your perfect room.")
        if st.button("Explore Rooms", use_container_width=True):
            go_to("Rooms")
            st.rerun()

    with col2:
        st.image(
            "https://images.unsplash.com/photo-1546069901-ba9599a7e63c",
            use_container_width=True
        )
        st.subheader("🍽️ Food Menu")
        st.write("Discover delicious food.")
        if st.button("Explore Food", use_container_width=True):
            go_to("Food")
            st.rerun()

    col3, col4 = st.columns(2)

    with col3:
        st.image(
            "https://images.unsplash.com/photo-1470770841072-f978cf4d019e",
            use_container_width=True
        )
        st.subheader("📍 Nearby Places")
        st.write("Explore beautiful destinations.")
        if st.button("Explore Places", use_container_width=True):
            go_to("Places")
            st.rerun()

    with col4:
        st.image(
            "https://images.unsplash.com/photo-1566073771259-6a8506099945",
            use_container_width=True
        )
        st.subheader("📅 Book Your Stay")
        st.write("Plan your next stay.")
        if st.button("Book Now", use_container_width=True):
            go_to("Booking")
            st.rerun()


# ---------------- ROOMS PAGE ----------------

elif st.session_state.page == "Rooms":

    st.title("🏠 Our Homestay Rooms")
    st.write("Choose a comfortable room for your stay.")

    rooms = [
        (
            "Standard Room",
            "https://images.unsplash.com/photo-1611892440504-42a792e24d32",
            "A comfortable room for a relaxing stay.",
            "₹1,500 / night"
        ),
        (
            "Deluxe Room",
            "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace",
            "A spacious room with a beautiful interior.",
            "₹2,500 / night"
        ),
        (
            "Family Room",
            "https://images.unsplash.com/photo-1618221195710-dd6b41faaea6",
            "A room suitable for family stays.",
            "₹3,000 / night"
        )
    ]

    for name, photo, description, price in rooms:
        st.image(photo, use_container_width=True)
        st.subheader(name)
        st.write(description)
        st.write("Price:", price)
        st.divider()

    if st.button("⬅ Back to Home"):
        go_to("Home")
        st.rerun()


# ---------------- FOOD PAGE ----------------

elif st.session_state.page == "Food":

    st.title("🍽️ Our Food Menu")
    st.write("Taste delicious homemade food.")

    foods = [
        (
            "Idli and Sambar",
            "https://images.unsplash.com/photo-1589301760014-d929f3979dbc",
            "Soft idlis served with sambar.",
            "₹60"
        ),
        (
            "Masala Dosa",
            "https://images.unsplash.com/photo-1668236543090-82eba5ee5976",
            "Crispy dosa with potato masala.",
            "₹80"
        ),
        (
            "Veg Meals",
            "https://images.unsplash.com/photo-1546833999-b9f581a1996d",
            "Traditional Indian vegetarian meal.",
            "₹120"
        ),
        (
            "Paneer Curry",
            "https://images.unsplash.com/photo-1631452180519-c014fe946bc7",
            "Delicious paneer curry.",
            "₹150"
        )
    ]

    for name, photo, description, price in foods:
        st.image(photo, use_container_width=True)
        st.subheader(name)
        st.write(description)
        st.write("Price:", price)
        st.divider()

    if st.button("⬅ Back to Home"):
        go_to("Home")
        st.rerun()


# ---------------- PLACES PAGE ----------------

elif st.session_state.page == "Places":

    st.title("📍 Nearby Tourist Places")

    st.write("Discover beautiful destinations.")

    st.image(
        "https://images.unsplash.com/photo-1470770841072-f978cf4d019e",
        caption="Beautiful Nature",
        use_container_width=True
    )

    st.subheader("Nature and Waterfalls")
    st.write("Explore nearby natural attractions.")

    st.image(
        "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b",
        caption="Mountain View",
        use_container_width=True
    )

    st.subheader("Hills and Viewpoints")
    st.write("Enjoy beautiful mountain scenery.")

    if st.button("⬅ Back to Home"):
        go_to("Home")
        st.rerun()


# ---------------- BOOKING PAGE ----------------

elif st.session_state.page == "Booking":

    st.title("📅 Book Your Stay")

    st.write("Plan your comfortable stay with us.")

    name = st.text_input("Guest Name")
    checkin = st.date_input("Check-in Date")
    checkout = st.date_input("Check-out Date")

    guests = st.number_input(
        "Number of Guests",
        min_value=1,
        max_value=20,
        value=1
    )

    if st.button("Submit Request"):

        if name.strip() and checkout > checkin:
            st.success("Your demo booking request is ready!")
            st.write("Guest:", name)
            st.write("Guests:", guests)
            st.write("Check-in:", checkin)
            st.write("Check-out:", checkout)
        else:
            st.error("Enter a name and a valid date range.")

    if st.button("⬅ Back to Home"):
        go_to("Home")
        st.rerun()


# ---------------- FOOTER ----------------

st.divider()
st.caption("© 2026 Our Staycation | Stay • Explore • Taste")

 
    
