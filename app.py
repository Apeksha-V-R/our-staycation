
import streamlit as st

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "chosen_room" not in st.session_state:
    st.session_state.chosen_room = ""

def go_to(page):
    st.session_state.page = page


# ---------------- WEBSITE DATA ----------------

rooms = {
    "Standard Room": {
        "price": 1500,
        "description": "Comfortable room for a relaxing stay.",
        "photos": [
            "https://images.unsplash.com/photo-1611892440504-42a792e24d32",
            "https://images.unsplash.com/photo-1616594039964-ae9021a400a0",
            "https://images.unsplash.com/photo-1590490360182-c33d57733427"
        ]
    },
    "Deluxe Room": {
        "price": 2500,
        "description": "Spacious room with beautiful interiors.",
        "photos": [
            "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace",
            "https://images.unsplash.com/photo-1618221195710-dd6b41faaea6",
            "https://images.unsplash.com/photo-1564078516393-cf04bd966897"
        ]
    },
    "Family Room": {
        "price": 3000,
        "description": "Comfortable accommodation for families.",
        "photos": [
            "https://images.unsplash.com/photo-1590490360182-c33d57733427",
            "https://images.unsplash.com/photo-1566665797739-1674de7a421a",
            "https://images.unsplash.com/photo-1611892440504-42a792e24d32"
        ]
    },
    "Luxury Room": {
        "price": 4000,
        "description": "Premium room for a special experience.",
        "photos": [
            "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace",
            "https://images.unsplash.com/photo-1618221195710-dd6b41faaea6",
            "https://images.unsplash.com/photo-1616594039964-ae9021a400a0"
        ]
    }
}

foods = {
    "Idli and Sambar": {
        "price": 60,
        "photo": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc",
        "description": "Soft idlis served with delicious sambar."
    },
    "Masala Dosa": {
        "price": 80,
        "photo": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976",
        "description": "Crispy dosa with potato masala."
    },
    "Veg Meals": {
        "price": 120,
        "photo": "https://images.unsplash.com/photo-1546833999-b9f581a1996d",
        "description": "Traditional Indian vegetarian meals."
    },
    "Paneer Curry": {
        "price": 150,
        "photo": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7",
        "description": "Delicious homemade paneer curry."
    },
    "Biriyani": {
        "price": 180,
        "photo": "https://images.unsplash.com/photo-1563379091339-03246963d96c",
        "description": "Flavourful and delicious biriyani."
    },
    "Poori": {
        "price": 70,
        "photo": "https://images.unsplash.com/photo-1601050690597-df0568f70950",
        "description": "Poori served with potato curry."
    }
}


# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("🏡 OUR STAYCATION")
st.sidebar.write("Stay • Explore • Taste")

pages = [
    "Home",
    "Homestay Rooms",
    "Food Menu",
    "Nearby Places",
    "Book Your Stay",
    "Contact Us"
]

selected_page = st.sidebar.radio(
    "Explore Pages",
    pages,
    index=pages.index(st.session_state.page)
)

st.session_state.page = selected_page


# ---------------- HOME PAGE ----------------

if st.session_state.page == "Home":

    st.title("🏡 OUR STAYCATION")
    st.subheader("Stay • Explore • Taste")

    st.write(
        "Welcome to Our Staycation! "
        "Discover beautiful homestays, "
        "delicious food and amazing places."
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
            rooms["Standard Room"]["photos"][0],
            use_container_width=True
        )
        st.subheader("🏠 Homestay Rooms")
        st.write("Find your perfect room.")
        if st.button("Explore Rooms", use_container_width=True):
            go_to("Homestay Rooms")
            st.rerun()

    with col2:
        st.image(
            foods["Masala Dosa"]["photo"],
            use_container_width=True
        )
        st.subheader("🍽️ Food Menu")
        st.write("Discover delicious food.")
        if st.button("Explore Food", use_container_width=True):
            go_to("Food Menu")
            st.rerun()

    col3, col4 = st.columns(2)

    with col3:
        st.image(
            "https://images.unsplash.com/photo-1470770841072-f978cf4d019e",
            use_container_width=True
        )
        st.subheader("📍 Nearby Places")
        if st.button("Explore Places", use_container_width=True):
            go_to("Nearby Places")
            st.rerun()

    with col4:
        st.image(
            "https://images.unsplash.com/photo-1566073771259-6a8506099945",
            use_container_width=True
        )
        st.subheader("📅 Book Your Stay")
        if st.button("Book Now", use_container_width=True):
            go_to("Book Your Stay")
            st.rerun()


# ---------------- ROOMS PAGE ----------------

elif st.session_state.page == "Homestay Rooms":

    st.title("🏠 Our Homestay Rooms")
    st.write("Explore our rooms and choose your favourite.")

    selected_room = st.selectbox(
        "Select your room",
        list(rooms.keys())
    )

    room = rooms[selected_room]

    st.header("🛏️ " + selected_room)
    st.write(room["description"])

    st.subheader("Room Photo Gallery")

    for photo in room["photos"]:
        st.image(photo, use_container_width=True)

    st.subheader("Room Pricing")
    st.write(f"₹{room['price']} per night")

    nights = st.number_input(
        "Number of nights",
        min_value=1,
        max_value=30,
        value=1,
        key="room_nights"
    )

    total_room = room["price"] * nights

    st.success(f"Estimated Room Cost: ₹{total_room}")

    if st.button("Select This Room"):
        st.session_state.chosen_room = selected_room
        st.success(f"You selected {selected_room}!")

    if st.button("Proceed to Booking"):
        st.session_state.chosen_room = selected_room
        go_to("Book Your Stay")
        st.rerun()


# ---------------- FOOD PAGE ----------------

elif st.session_state.page == "Food Menu":

    st.title("🍽️ Our Food Menu")
    st.write("Explore our delicious homemade food.")

    st.info("Select the food items you want to order.")

    selected_foods = []

    for name, details in foods.items():

        st.divider()

        col1, col2 = st.columns([1, 1])

        with col1:
            st.image(
                details["photo"],
                use_container_width=True
            )

        with col2:
            st.subheader(name)
            st.write(details["description"])
            st.write(f"Price: ₹{details['price']}")

            chosen = st.checkbox(
                "Select " + name,
                key="food_" + name
            )

            if chosen:
                selected_foods.append(name)

                quantity = st.number_input(
                    "Quantity",
                    min_value=1,
                    max_value=20,
                    value=1,
                    key="quantity_" + name
                )

    total_food = sum(
        foods[name]["price"] *
        st.session_state["quantity_" + name]
        for name in selected_foods
    )

    st.divider()
    st.header("🛒 Your Food Order")

    if selected_foods:

        for name in selected_foods:
            quantity = st.session_state["quantity_" + name]
            price = foods[name]["price"] * quantity

            st.write(
                f"✅ {name} × {quantity} = ₹{price}"
            )

        st.success(f"Total Food Bill: ₹{total_food}")

        if st.button("Confirm Food Selection"):
            st.success("Your food selection is ready!")

    else:
        st.write("No food items selected yet.")

# ---------------- NEARBY PLACES PAGE ----------------

elif st.session_state.page == "Nearby Places":

    st.title("📍 Nearby Tourist Places")
    st.write("Discover beautiful destinations around us.")

    places = [
        (
            "Nature and Waterfalls",
            "https://images.unsplash.com/photo-1432405972618-c60b0225b8f9",
            "Explore beautiful waterfalls and nature."
        ),
        (
            "Hills and Viewpoints",
            "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b",
            "Enjoy peaceful mountain views."
        ),
        (
            "Beautiful Lakes",
            "https://images.unsplash.com/photo-1470770841072-f978cf4d019e",
            "Relax near beautiful lakes."
        )
    ]

    for name, photo, description in places:
        st.image(photo, use_container_width=True)
        st.subheader(name)
        st.write(description)
        st.divider()


# ---------------- BOOKING PAGE ----------------

elif st.session_state.page == "Book Your Stay":

    st.title("📅 Book Your Stay")
    st.write("Plan your comfortable stay with us.")

    with st.form("booking_form"):

        name = st.text_input("Guest Name")
        phone = st.text_input("Phone Number")

        selected = st.selectbox(
            "Choose Room",
            list(rooms.keys()),
            index=(
                list(rooms.keys()).index(
                    st.session_state.chosen_room
                )
                if st.session_state.chosen_room in rooms
                else 0
            )
        )

        checkin = st.date_input("Check-in Date")
        checkout = st.date_input("Check-out Date")

        guests = st.number_input(
            "Number of Guests",
            min_value=1,
            max_value=20,
            value=1
        )

        submitted = st.form_submit_button("Submit Booking Request")

        if submitted:

            if not name.strip() or not phone.strip():
                st.error("Please enter your name and phone number.")

            elif checkout <= checkin:
                st.error("Check-out must be after check-in.")

            else:
                st.success("Booking request details submitted!")
                st.write("Guest:", name)
                st.write("Phone:", phone)
                st.write("Room:", selected)
                st.write("Guests:", guests)
                st.write("Check-in:", checkin)
                st.write("Check-out:", checkout)


# ---------------- CONTACT PAGE ----------------

elif st.session_state.page == "Contact Us":

    st.title("📞 Contact Us")

    st.write("We would love to hear from you!")

    st.text_input("Your Name")
    st.text_input("Your Email")
    st.text_area("Your Message")

    if st.button("Send Message"):
        st.success("Thank you for contacting Our Staycation!")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "© 2026 Our Staycation | "
    "Your Home Away From Home ❤️"
)
