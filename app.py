
import streamlit as st
from streamlit_geolocation import streamlit_geolocation
from geopy.geocoders import Nominatim

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# ---------------- LANGUAGE ----------------

LANG = {
    "English": {
        "tagline": "Discover. Explore. Stay.",
        "choose": "Choose your language",
        "location": "Discover your location",
        "detect": "Detect My Location 📍",
        "city": "Or select your city",
        "food": "Famous Food",
        "places": "Famous Places",
        "rooms": "Explore Rooms",
        "select": "Select",
        "details": "Details",
        "price": "Price",
        "selected": "Your selection",
        "welcome": "Welcome to Our Staycation!",
        "permission": "Allow location access in your browser.",
        "notfound": "Location could not be detected. Select your city manually.",
        "about": "Explore local food, beautiful destinations and comfortable stays.",
        "back": "Back to Home",
        "book": "Select this room",
        "choosefood": "Select this food",
        "selectedroom": "Selected room",
        "selectedfood": "Selected food"
    },
    "Kannada": {
        "tagline": "ಅನ್ವೇಷಿಸಿ. ಸುತ್ತಾಡಿ. ತಂಗಿರಿ.",
        "choose": "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "location": "ನಿಮ್ಮ ಸ್ಥಳವನ್ನು ತಿಳಿಯಿರಿ",
        "detect": "ನನ್ನ ಸ್ಥಳ ಪತ್ತೆಹಚ್ಚಿ 📍",
        "city": "ಅಥವಾ ನಿಮ್ಮ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "food": "ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳು",
        "places": "ಪ್ರಸಿದ್ಧ ಸ್ಥಳಗಳು",
        "rooms": "ಕೊಠಡಿಗಳನ್ನು ವೀಕ್ಷಿಸಿ",
        "select": "ಆಯ್ಕೆಮಾಡಿ",
        "details": "ವಿವರಗಳು",
        "price": "ಬೆಲೆ",
        "selected": "ನಿಮ್ಮ ಆಯ್ಕೆ",
        "welcome": "Our Staycation ಗೆ ಸ್ವಾಗತ!",
        "permission": "ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಸ್ಥಳ ಅನುಮತಿಯನ್ನು ನೀಡಿ.",
        "notfound": "ಸ್ಥಳ ಪತ್ತೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "about": "ಸ್ಥಳೀಯ ಆಹಾರ, ಸುಂದರ ಪ್ರವಾಸಿ ತಾಣಗಳು ಮತ್ತು ವಸತಿ ಸೌಲಭ್ಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "back": "ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "book": "ಈ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "choosefood": "ಈ ಆಹಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "selectedroom": "ಆಯ್ಕೆ ಮಾಡಿದ ಕೊಠಡಿ",
        "selectedfood": "ಆಯ್ಕೆ ಮಾಡಿದ ಆಹಾರ"
    }
}

# ---------------- DESTINATION DATA ----------------

DATA = {
    "Bengaluru": {
        "food": [
            {
                "name": "Masala Dosa",
                "kn": "ಮಸಾಲೆ ದೋಸೆ",
                "price": "₹80",
                "image": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=700",
                "description": "A famous South Indian crispy dosa."
            },
            {
                "name": "Idli Vada",
                "kn": "ಇಡ್ಲಿ ವಡೆ",
                "price": "₹60",
                "image": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=700",
                "description": "Soft idlis served with vada and chutney."
            }
        ],
        "places": [
            {
                "name": "Lalbagh Botanical Garden",
                "kn": "ಲಾಲ್‌ಬಾಗ್ ಸಸ್ಯೋದ್ಯಾನ",
                "image": "https://images.unsplash.com/photo-1590050752117-23a9d7fc6a7b?w=700",
                "description": "A beautiful botanical garden."
            },
            {
                "name": "Bangalore Palace",
                "kn": "ಬೆಂಗಳೂರು ಅರಮನೆ",
                "image": "https://images.unsplash.com/photo-1590766940554-634a7ed414e1?w=700",
                "description": "A famous historic palace."
            }
        ]
    },

    "Mysuru": {
        "food": [
            {
                "name": "Mysore Masala Dosa",
                "kn": "ಮೈಸೂರು ಮಸಾಲೆ ದೋಸೆ",
                "price": "₹90",
                "image": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=700",
                "description": "A popular Mysuru-style dosa."
            },
            {
                "name": "Mysore Pak",
                "kn": "ಮೈಸೂರು ಪಾಕ್",
                "price": "₹100",
                "image": "https://images.unsplash.com/photo-1605197161470-5d6b1e4f1c49?w=700",
                "description": "A traditional Mysuru sweet."
            }
        ],
        "places": [
            {
                "name": "Mysore Palace",
                "kn": "ಮೈಸೂರು ಅರಮನೆ",
                "image": "https://images.unsplash.com/photo-1600112356915-089abb8fc71a?w=700",
                "description": "The beautiful royal palace of Mysuru."
            },
            {
                "name": "Chamundi Hills",
                "kn": "ಚಾಮುಂಡಿ ಬೆಟ್ಟ",
                "image": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?w=700",
                "description": "A scenic hill destination."
            }
        ]
    },

    "Madikeri": {
        "food": [
            {
                "name": "Coorg Pandi Curry",
                "kn": "ಕೊಡಗಿನ ಪಾಂಡಿ ಕರಿ",
                "price": "₹250",
                "image": "https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=700",
                "description": "A traditional Coorg speciality."
            },
            {
                "name": "Akki Rotti",
                "kn": "ಅಕ್ಕಿ ರೊಟ್ಟಿ",
                "price": "₹70",
                "image": "https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?w=700",
                "description": "Traditional rice-based flatbread."
            }
        ],
        "places": [
            {
                "name": "Abbey Falls",
                "kn": "ಅಬ್ಬೆ ಜಲಪಾತ",
                "image": "https://images.unsplash.com/photo-1432405972618-c60b0225b8f9?w=700",
                "description": "A beautiful waterfall surrounded by greenery."
            },
            {
                "name": "Raja's Seat",
                "kn": "ರಾಜಾಸೀಟ್",
                "image": "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=700",
                "description": "A scenic viewpoint."
            }
        ]
    }
}

ROOMS = [
    {
        "name": "Deluxe Room",
        "kn": "ಡಿಲಕ್ಸ್ ಕೊಠಡಿ",
        "price": "₹1,500 / night",
        "image": "https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=900",
        "description": "A comfortable room with modern facilities."
    },
    {
        "name": "Mountain View Room",
        "kn": "ಪರ್ವತ ನೋಟದ ಕೊಠಡಿ",
        "price": "₹2,000 / night",
        "image": "https://images.unsplash.com/photo-1510798831971-661eb04b3739?w=900",
        "description": "Enjoy a peaceful mountain view."
    },
    {
        "name": "Luxury Suite",
        "kn": "ಐಷಾರಾಮಿ ಸೂಟ್",
        "price": "₹3,000 / night",
        "image": "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=900",
        "description": "A spacious and elegant stay."
    },
    {
        "name": "Nature Cottage",
        "kn": "ಪ್ರಕೃತಿ ಕಾಟೇಜ್",
        "price": "₹2,500 / night",
        "image": "https://images.unsplash.com/photo-1449158743715-0a90ebb6d2d8?w=900",
        "description": "A peaceful cottage surrounded by nature."
    }
]

# ---------------- SESSION STATE ----------------

if "language" not in st.session_state:
    st.session_state.language = "English"

if "page" not in st.session_state:
    st.session_state.page = "home"

if "city" not in st.session_state:
    st.session_state.city = "Bengaluru"

if "room" not in st.session_state:
    st.session_state.room = None

if "food" not in st.session_state:
    st.session_state.food = None

if "place" not in st.session_state:
    st.session_state.place = None

language = st.session_state.language
t = LANG[language]
city = st.session_state.city

def item_name(item):
    return item["kn"] if language == "Kannada" else item["name"]

def show_back():
    if st.button("⬅ " + t["back"]):
        st.session_state.page = "home"
        st.rerun()

# ---------------- HEADER ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f7f8f2;
}
.main-title {
    color: #23543b;
    text-align: center;
    font-size: 43px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #647568;
    font-size: 17px;
}
div.stButton > button {
    border-radius: 10px;
    background-color: #286044;
    color: white;
    min-height: 42px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🏡 Our Staycation</p>',
            unsafe_allow_html=True)
st.markdown(
    f'<p class="subtitle">{t["tagline"]}</p>',
    unsafe_allow_html=True
)

# ---------------- LANGUAGE SELECTOR ----------------

st.markdown("### 🌐 " + t["choose"])

selected_language = st.radio(
    "Language",
    ["English", "Kannada"],
    horizontal=True,
    index=0 if language == "English" else 1,
    label_visibility="collapsed"
)

if selected_language != language:
    st.session_state.language = selected_language
    st.rerun()

language = st.session_state.language
t = LANG[language]

st.divider()

# ---------------- HOME PAGE ----------------

if st.session_state.page == "home":

    st.markdown("## " + t["welcome"])
    st.write(t["about"])

    st.markdown("### 📍 " + t["location"])

    if st.button(t["detect"]):
        st.session_state.detect_location = True

    if st.session_state.get("detect_location", False):
        try:
            location_data = streamlit_geolocation()

            if location_data and location_data.get("latitude"):
                geolocator = Nominatim(
                    user_agent="our_staycation_app"
                )
                location = geolocator.reverse(
                    f'{location_data["latitude"]},'
                    f'{location_data["longitude"]}',
                    timeout=10
                )

                if location:
                    address = location.raw.get("address", {})
                    detected_city = (
                        address.get("city")
                        or address.get("town")
                        or address.get("municipality")
                        or address.get("county")
                    )

                    st.success("Detected location: " + str(detected_city))

                    if detected_city:
                        city_text = str(detected_city).lower()

                        if "mysore" in city_text or "mysuru" in city_text:
                            st.session_state.city = "Mysuru"
                        elif "madikeri" in city_text or "kodagu" in city_text:
                            st.session_state.city = "Madikeri"
                        elif "bengaluru" in city_text or "bangalore" in city_text:
                            st.session_state.city = "Bengaluru"
                        else:
                            st.info(
                                "This city is not yet in our sample database. "
                                "Please select a supported city below."
                            )
                else:
                    st.warning(t["notfound"])

        except Exception:
            st.warning(t["notfound"])

    st.markdown("### " + t["city"])

    selected_city = st.selectbox(
        "City",
        ["Bengaluru", "Mysuru", "Madikeri"],
        index=["Bengaluru", "Mysuru", "Madikeri"].index(
            st.session_state.city
        )
    )

    if selected_city != st.session_state.city:
        st.session_state.city = selected_city
        st.rerun()

    city = st.session_state.city

    st.info("📍 " + city)

    st.divider()

    # FOOD

    st.markdown("## 🍽️ " + t["food"])

    food_items = DATA[city]["food"]
    cols = st.columns(2)

    for i, food in enumerate(food_items):
        with cols[i % 2]:
            st.image(food["image"], use_container_width=True)
            st.subheader(item_name(food))
            st.write(food["description"])
            st.write(t["price"] + ": " + food["price"])

            if st.button(
                t["choosefood"],
                key="food_" + city + str(i)
            ):
                st.session_state.food = food
                st.session_state.page = "food_details"
                st.rerun()

    st.divider()

    # PLACES

    st.markdown("## 📍 " + t["places"])

    place_items = DATA[city]["places"]
    cols = st.columns(2)

    for i, place in enumerate(place_items):
        with cols[i % 2]:
            st.image(place["image"], use_container_width=True)
            st.subheader(item_name(place))
            st.write(place["description"])

            if st.button(
                t["details"],
                key="place_" + city + str(i)
            ):
                st.session_state.place = place
                st.session_state.page = "place_details"
                st.rerun()

    st.divider()

    # ROOMS

    st.markdown("## 🏡 " + t["rooms"])

    cols = st.columns(2)

    for i, room in enumerate(ROOMS):
        with cols[i % 2]:
            st.image(room["image"], use_container_width=True)
            st.subheader(item_name(room))
            st.write(room["description"])
            st.write(t["price"] + ": " + room["price"])

            if st.button(
                t["book"],
                key="room_" + str(i)
            ):
                st.session_state.room = room
                st.session_state.page = "room_details"
                st.rerun()

    st.divider()

    st.markdown("### ⭐ " + t["selected"])

    if st.session_state.food:
        st.write(t["selectedfood"] + ": " +
                 item_name(st.session_state.food))

    if st.session_state.room:
        st.write(t["selectedroom"] + ": " +
                 item_name(st.session_state.room))


# ---------------- FOOD DETAILS ----------------

elif st.session_state.page == "food_details":

    show_back()

    food = st.session_state.food

    st.title("🍽️ " + item_name(food))
    st.image(food["image"], use_container_width=True)
    st.write(food["description"])
    st.subheader(t["price"] + ": " + food["price"])

    if st.button(t["choosefood"]):
        st.success(t["selectedfood"] + ": " + item_name(food))


# ---------------- PLACE DETAILS ----------------

elif st.session_state.page == "place_details":

    show_back()

    place = st.session_state.place

    st.title("📍 " + item_name(place))
    st.image(place["image"], use_container_width=True)
    st.write(place["description"])


# ---------------- ROOM DETAILS ----------------

elif st.session_state.page == "room_details":

    show_back()

    room = st.session_state.room

    st.title("🏡 " + item_name(room))
    st.image(room["image"], use_container_width=True)
    st.write(room["description"])
    st.subheader(t["price"] + ": " + room["price"])

    if st.button(t["book"]):
        st.success(t["selectedroom"] + ": " + item_name(room))

st.divider()

st.markdown(
    "<center>🏡 Our Staycation | Discover. Explore. Stay.</center>",
    unsafe_allow_html=True
)

    
