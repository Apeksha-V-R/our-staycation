
import streamlit as st
from streamlit_geolocation import streamlit_geolocation
from geopy.geocoders import Nominatim
from urllib.parse import quote

# ==========================================
# OUR STAYCATION
# ==========================================

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# ==========================================
# LANGUAGE
# ==========================================

LANG = {
    "English": {
        "welcome": "Discover Your Perfect Staycation",
        "subtitle": "Explore beautiful places, delicious food and comfortable rooms.",
        "city": "Select your city",
        "location": "Detect My Location",
        "detected": "Detected location",
        "food": "Famous Foods",
        "places": "Nearby Places",
        "rooms": "Choose Your Room",
        "price": "Approximate Price",
        "distance": "Approximate Distance",
        "view": "View Details",
        "select": "Select",
        "selected": "Selected",
        "menu": "Explore Our Staycation",
        "home": "Home",
        "total": "Estimated total",
        "map": "View on Google Maps",
        "about": "Prices and distances are approximate and may vary.",
        "food_heading": "Taste the Local Specialities",
        "place_heading": "Explore Nearby Attractions",
        "room_heading": "Find Your Comfortable Stay",
        "back": "Back to Home",
        "no_location": "Location could not be detected. Please select your city manually.",
        "food_cart": "Your Food Selection",
        "room_cart": "Your Room Selection",
        "quantity": "Quantity",
        "confirm": "Your Selection",
        "contact": "Contact the homestay for final availability and booking."
    },
    "ಕನ್ನಡ": {
        "welcome": "ನಿಮ್ಮ ಸುಂದರ ವಾಸ್ತವ್ಯವನ್ನು ಕಂಡುಕೊಳ್ಳಿ",
        "subtitle": "ಸುಂದರ ಸ್ಥಳಗಳು, ರುಚಿಕರ ಆಹಾರ ಮತ್ತು ಆರಾಮದಾಯಕ ಕೊಠಡಿಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "city": "ನಿಮ್ಮ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "location": "ನನ್ನ ಸ್ಥಳವನ್ನು ಪತ್ತೆಹಚ್ಚಿ",
        "detected": "ಪತ್ತೆಯಾದ ಸ್ಥಳ",
        "food": "ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳು",
        "places": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳು",
        "rooms": "ನಿಮ್ಮ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "price": "ಅಂದಾಜು ಬೆಲೆ",
        "distance": "ಅಂದಾಜು ದೂರ",
        "view": "ವಿವರಗಳನ್ನು ನೋಡಿ",
        "select": "ಆಯ್ಕೆಮಾಡಿ",
        "selected": "ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ",
        "menu": "ನಮ್ಮ ಸ್ಟೇಕೇಶನ್ ಅನ್ವೇಷಿಸಿ",
        "home": "ಮುಖಪುಟ",
        "total": "ಅಂದಾಜು ಒಟ್ಟು ಬೆಲೆ",
        "map": "ಗೂಗಲ್ ಮ್ಯಾಪ್‌ನಲ್ಲಿ ನೋಡಿ",
        "about": "ಬೆಲೆ ಮತ್ತು ದೂರ ಅಂದಾಜು ಮಾತ್ರ. ಬದಲಾಗಬಹುದು.",
        "food_heading": "ಸ್ಥಳೀಯ ವಿಶೇಷ ಆಹಾರಗಳನ್ನು ಸವಿಯಿರಿ",
        "place_heading": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳನ್ನು ಅನ್ವೇಷಿಸಿ",
        "room_heading": "ನಿಮ್ಮ ಆರಾಮದಾಯಕ ಕೊಠಡಿಯನ್ನು ಹುಡುಕಿ",
        "back": "ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "no_location": "ಸ್ಥಳ ಪತ್ತೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "food_cart": "ನಿಮ್ಮ ಆಹಾರದ ಆಯ್ಕೆ",
        "room_cart": "ನಿಮ್ಮ ಕೊಠಡಿಯ ಆಯ್ಕೆ",
        "quantity": "ಪ್ರಮಾಣ",
        "confirm": "ನಿಮ್ಮ ಆಯ್ಕೆ",
        "contact": "ಬುಕಿಂಗ್‌ಗಾಗಿ ಹೋಂಸ್ಟೇ ಸಂಪರ್ಕಿಸಿ."
    }
}

# ==========================================
# IMAGE LINKS
# ==========================================

FOOD_IMAGES = [
    "https://images.unsplash.com/photo-1565557623262-b51c2513a641",
    "https://images.unsplash.com/photo-1589302168068-964664d93dc0",
    "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8",
    "https://images.unsplash.com/photo-1601050690597-df0568f70950",
    "https://images.unsplash.com/photo-1603894584373-5ac82b2ae398",
    "https://images.unsplash.com/photo-1547592180-85f173990554"
]

PLACE_IMAGES = [
    "https://images.unsplash.com/photo-1470770841072-f978cf4d019e",
    "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
    "https://images.unsplash.com/photo-1472396961693-142e6e269027",
    "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b",
    "https://images.unsplash.com/photo-1501785888041-af3ef285b470",
    "https://images.unsplash.com/photo-1441974231531-c6227db76b6e"
]

ROOM_IMAGES = [
    "https://images.unsplash.com/photo-1611892440504-42a792e24d32",
    "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace",
    "https://images.unsplash.com/photo-1611892440504-42a792e24d32",
    "https://images.unsplash.com/photo-1590490360182-c33d57733427"
]

# ==========================================
# CITY DATA
# Food format: English, Kannada, price
# Place format: English, Kannada, distance in km
# Distances are approximate from city centre.
# ==========================================

DATA = {

    "Bengaluru": {
        "ಕನ್ನಡ": "ಬೆಂಗಳೂರು",
        "foods": [
            ("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", 80),
            ("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", 50),
            ("Bisi Bele Bath", "ಬಿಸಿ ಬೇಳೆ ಬಾತ್", 90),
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 100),
            ("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", 60),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", 30)
        ],
        "places": [
            ("Lalbagh Botanical Garden", "ಲಾಲ್‌ಬಾಗ್ ಉದ್ಯಾನವನ", 4),
            ("Cubbon Park", "ಕಬ್ಬನ್ ಪಾರ್ಕ್", 3),
            ("Bangalore Palace", "ಬೆಂಗಳೂರು ಅರಮನೆ", 5),
            ("ISKCON Temple", "ಇಸ್ಕಾನ್ ದೇವಸ್ಥಾನ", 8),
            ("Bannerghatta Biological Park", "ಬನ್ನೇರುಘಟ್ಟ ಉದ್ಯಾನವನ", 22),
            ("Nandi Hills", "ನಂದಿ ಬೆಟ್ಟ", 60)
        ]
    },

    "Mysuru": {
        "ಕನ್ನಡ": "ಮೈಸೂರು",
        "foods": [
            ("Mysore Masala Dosa", "ಮೈಸೂರು ಮಸಾಲೆ ದೋಸೆ", 90),
            ("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", 60),
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 100),
            ("Mysore Bonda", "ಮೈಸೂರು ಬೋಂಡಾ", 50),
            ("Idli Sambar", "ಇಡ್ಲಿ ಸಾಂಬಾರ್", 50),
            ("Puliyogare", "ಪುಳಿಯೋಗರೆ", 70)
        ],
        "places": [
            ("Mysore Palace", "ಮೈಸೂರು ಅರಮನೆ", 2),
            ("Chamundi Hills", "ಚಾಮುಂಡಿ ಬೆಟ್ಟ", 13),
            ("Brindavan Gardens", "ಬೃಂದಾವನ ಉದ್ಯಾನವನ", 22),
            ("Mysore Zoo", "ಮೈಸೂರು ಮೃಗಾಲಯ", 3),
            ("St. Philomena's Church", "ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್", 3),
            ("Karanji Lake", "ಕಾರಂಜಿ ಕೆರೆ", 4)
        ]
    },

    "Madikeri": {
        "ಕನ್ನಡ": "ಮಡಿಕೇರಿ",
        "foods": [
            ("Coorg Pandi Curry", "ಕೊಡವ ಪಾಂಡಿ ಕರಿ", 250),
            ("Kadambuttu", "ಕಡಂಬಟ್ಟು", 100),
            ("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", 80),
            ("Bamboo Shoot Curry", "ಬಿದಿರು ಮೊಳಕೆ ಕರಿ", 150),
            ("Coorg Coffee", "ಕೊಡಗು ಕಾಫಿ", 50),
            ("Noolputtu", "ನೂಲ್ಪುಟ್ಟು", 100)
        ],
        "places": [
            ("Abbey Falls", "ಅಬ್ಬೆ ಜಲಪಾತ", 8),
            ("Raja's Seat", "ರಾಜಾ ಸೀಟ್", 2),
            ("Madikeri Fort", "ಮಡಿಕೇರಿ ಕೋಟೆ", 1),
            ("Omkareshwara Temple", "ಓಂಕಾರೇಶ್ವರ ದೇವಸ್ಥಾನ", 1),
            ("Mandalpatti View Point", "ಮಂಡಲಪಟ್ಟಿ ವೀಕ್ಷಣಾ ಸ್ಥಳ", 18),
            ("Dubare Elephant Camp", "ದುಬಾರೆ ಆನೆ ಶಿಬಿರ", 30)
        ]
    },

    "Ramanagara": {
        "ಕನ್ನಡ": "ರಾಮನಗರ",
        "foods": [
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 70),
            ("Thatte Idli", "ತಟ್ಟೆ ಇಡ್ಲಿ", 40),
            ("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", 60),
            ("Bisi Bele Bath", "ಬಿಸಿ ಬೇಳೆ ಬಾತ್", 70),
            ("Mango Pickle Meal", "ಮಾವಿನಕಾಯಿ ಉಪ್ಪಿನಕಾಯಿ ಊಟ", 100),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", 25)
        ],
        "places": [
            ("Ramadevara Betta", "ರಾಮದೇವರ ಬೆಟ್ಟ", 4),
            ("Janapada Loka", "ಜಾನಪದ ಲೋಕ", 8),
            ("Channapatna Toy Town", "ಚನ್ನಪಟ್ಟಣ ಗೊಂಬೆಗಳ ನಗರ", 15),
            ("Kanva Reservoir", "ಕಣ್ವ ಜಲಾಶಯ", 13),
            ("Savandurga Hills", "ಸಾವನದುರ್ಗ ಬೆಟ್ಟ", 35),
            ("Mekedatu", "ಮೇಕೆದಾಟು", 45)
        ]
    },

    "Pavagada": {
        "ಕನ್ನಡ": "ಪಾವಗಡ",
        "foods": [
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 60),
            ("Jowar Roti", "ಜೋಳದ ರೊಟ್ಟಿ", 50),
            ("Benne Dosa", "ಬೆಣ್ಣೆ ದೋಸೆ", 70),
            ("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", 40),
            ("Puliyogare", "ಪುಳಿಯೋಗರೆ", 50),
            ("Curd Rice", "ಮೊಸರನ್ನ", 40)
        ],
        "places": [
            ("Pavagada Fort", "ಪಾವಗಡ ಕೋಟೆ", 2),
            ("Shani Temple", "ಶನಿ ದೇವಸ್ಥಾನ", 3),
            ("Madhugiri Fort", "ಮಧುಗಿರಿ ಕೋಟೆ", 35),
            ("Penukonda Fort", "ಪೆನುಕೊಂಡ ಕೋಟೆ", 45),
            ("Jayamangali Blackbuck Reserve", "ಜಯಮಂಗಲಿ ಕೃಷ್ಣಮೃಗ ಅಭಯಾರಣ್ಯ", 35),
            ("Yoganarasimha Temple", "ಯೋಗನರಸಿಂಹ ದೇವಸ್ಥಾನ", 12)
        ]
    },

    "Shivamogga": {
        "ಕನ್ನಡ": "ಶಿವಮೊಗ್ಗ",
        "foods": [
            ("Neer Dosa", "ನೀರ್ ದೋಸೆ", 60),
            ("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", 70),
            ("Kane Fish Fry", "ಕಾಣೆ ಮೀನು ಫ್ರೈ", 220),
            ("Mangalore Buns", "ಮಂಗಳೂರು ಬನ್ಸ್", 50),
            ("Pathrode", "ಪತ್ರೊಡೆ", 80),
            ("Kadubu", "ಕಡುಬು", 60)
        ],
        "places": [
            ("Jog Falls", "ಜೋಗ ಜಲಪಾತ", 100),
            ("Sakrebailu Elephant Camp", "ಸಕ್ರೆಬೈಲು ಆನೆ ಶಿಬಿರ", 14),
            ("Gajanur Dam", "ಗಾಜನೂರು ಅಣೆಕಟ್ಟು", 12),
            ("Kavaledurga Fort", "ಕವಲೇದುರ್ಗ ಕೋಟೆ", 80),
            ("Tyavarekoppa Lion Safari", "ತ್ಯಾವರೆಕೊಪ್ಪ ಸಿಂಹ ಸಫಾರಿ", 10),
            ("Kodachadri Hills", "ಕೊಡಚಾದ್ರಿ ಬೆಟ್ಟ", 115)
        ]
    }
}

# ==========================================
# ROOM DATA
# ==========================================

ROOMS = [
    {
        "name": "Standard Room",
        "kn": "ಸಾಮಾನ್ಯ ಕೊಠಡಿ",
        "price": 1000,
        "desc": "A simple and comfortable room.",
        "desc_kn": "ಸರಳ ಮತ್ತು ಆರಾಮದಾಯಕ ಕೊಠಡಿ."
    },
    {
        "name": "Deluxe Room",
        "kn": "ಡೆಲಕ್ಸ್ ಕೊಠಡಿ",
        "price": 1800,
        "desc": "Spacious room with comfortable facilities.",
        "desc_kn": "ಆರಾಮದಾಯಕ ಸೌಲಭ್ಯಗಳಿರುವ ವಿಶಾಲ ಕೊಠಡಿ."
    },
    {
        "name": "Family Room",
        "kn": "ಕುಟುಂಬ ಕೊಠಡಿ",
        "price": 2500,
        "desc": "A room suitable for families.",
        "desc_kn": "ಕುಟುಂಬಗಳಿಗೆ ಸೂಕ್ತವಾದ ಕೊಠಡಿ."
    },
    {
        "name": "Premium Room",
        "kn": "ಪ್ರೀಮಿಯಂ ಕೊಠಡಿ",
        "price": 3200,
        "desc": "A premium stay experience.",
        "desc_kn": "ವಿಶೇಷ ಆರಾಮದಾಯಕ ವಾಸ್ತವ್ಯ."
    }
]

# ==========================================
# SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "selected_foods" not in st.session_state:
    st.session_state.selected_foods = {}

if "selected_room" not in st.session_state:
    st.session_state.selected_room = None

if "city" not in st.session_state:
    st.session_state.city = "Bengaluru"

# ==========================================
# LANGUAGE SELECTION
# ==========================================

st.title("🏡 OUR STAYCATION")

language = st.radio(
    "Choose Your Language / ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
    ["English", "ಕನ್ನಡ"],
    horizontal=True
)

T = LANG[language]
kn = language == "ಕನ್ನಡ"

st.divider()

# ==========================================
# LOCATION DETECTION
# ==========================================

def detect_city():
    try:
        location = streamlit_geolocation()

        if location and location.get("latitude") is not None:
            lat = location["latitude"]
            lon = location["longitude"]

            geolocator = Nominatim(
                user_agent="our_staycation_app"
            )

            address = geolocator.reverse(
                (lat, lon),
                language="en",
                timeout=8
            )

            if address:
                address_data = address.raw.get("address", {})
                city_text = " ".join([
                    str(address_data.get("city", "")),
                    str(address_data.get("town", "")),
                    str(address_data.get("village", "")),
                    str(address_data.get("county", "")),
                    str(address_data.get("state_district", ""))
                ]).lower()

                aliases = {
                    "Bengaluru": ["bengaluru", "bangalore"],
                    "Mysuru": ["mysuru", "mysore"],
                    "Madikeri": ["madikeri", "coorg"],
                    "Ramanagara": ["ramanagara", "ramanagaram"],
                    "Pavagada": ["pavagada"],
                    "Shivamogga": ["shivamogga", "shimoga"]
                }

                for city, names in aliases.items():
                    if any(name in city_text for name in names):
                        return city

    except Exception:
        return None

    return None

# ==========================================
# HEADER
# ==========================================

st.header(T["welcome"])
st.write(T["subtitle"])

if st.button("📍 " + T["location"]):
    detected = detect_city()

    if detected:
        st.session_state.city = detected
        st.success(
            T["detected"] + ": " +
            (DATA[detected]["ಕನ್ನಡ"] if kn else detected)
        )
    else:
        st.warning(T["no_location"])

city_options = list(DATA.keys())

selected_city = st.selectbox(
    T["city"],
    city_options,
    index=city_options.index(st.session_state.city),
    format_func=lambda x: DATA[x]["ಕನ್ನಡ"] if kn else x
)

st.session_state.city = selected_city
city_data = DATA[selected_city]
display_city = city_data["ಕನ್ನಡ"] if kn else selected_city

st.markdown(f"## 📍 {display_city}")

st.divider()

# ==========================================
# MAIN NAVIGATION
# ==========================================

st.subheader(T["menu"])

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🏠 " + T["home"], use_container_width=True):
        st.session_state.page = "Home"

with col2:
    if st.button("🍛 " + T["food"], use_container_width=True):
        st.session_state.page = "Food"

with col3:
    if st.button("🌄 " + T["places"], use_container_width=True):
        st.session_state.page = "Places"

with col4:
    if st.button("🛏️ " + T["rooms"], use_container_width=True):
        st.session_state.page = "Rooms"

st.divider()

# ==========================================
# FOOD PAGE
# ==========================================

if st.session_state.page == "Food":

    st.header("🍛 " + T["food_heading"])

    st.write(display_city)

    for i, item in enumerate(city_data["foods"]):

        name = item[1] if kn else item[0]
        price = item[2]

        with st.container(border=True):
            col1, col2 = st.columns([1, 2])

            with col1:
                st.image(
                    FOOD_IMAGES[i % len(FOOD_IMAGES)],
                    use_container_width=True
                )

            with col2:
                st.subheader(name)
                st.write(f"💰 {T['price']}: ₹{price} / plate")

                quantity = st.number_input(
                    T["quantity"],
                    min_value=0,
                    max_value=20,
                    value=st.session_state.selected_foods.get(
                        item[0], 0
                    ),
                    key=f"food_{selected_city}_{i}"
                )

                st.session_state.selected_foods[item[0]] = quantity

    food_total = sum(
        item[2] * st.session_state.selected_foods.get(item[0], 0)
        for item in city_data["foods"]
    )

    st.divider()
    st.subheader(T["food_cart"])
    st.metric(T["total"], f"₹{food_total}")

# ==========================================
# NEARBY PLACES PAGE
# ==========================================

elif st.session_state.page == "Places":

    st.header("🌄 " + T["place_heading"])

    st.write(
        "📍 " + display_city +
        " | " + T["about"]
    )

    for i, place in enumerate(city_data["places"]):

        name = place[1] if kn else place[0]
        distance = place[2]

        with st.container(border=True):

            col1, col2 = st.columns([1, 2])

            with col1:
                st.image(
                    PLACE_IMAGES[i % len(PLACE_IMAGES)],
                    use_container_width=True
                )

            with col2:
                st.subheader(name)

                st.write(
                    f"📏 {T['distance']}: **Approximately {distance} km**"
                )

                st.caption(
                    "Estimated distance from " + selected_city +
                    " city centre. Actual road distance may vary."
                )

                map_url = (
                    "https://www.google.com/maps/search/?api=1&query="
                    + quote(place[0] + ", " + selected_city + ", Karnataka")
                )

                st.link_button(
                    "📍 " + T["map"],
                    map_url,
                    use_container_width=True
                )

# ==========================================
# ROOMS PAGE
# ==========================================

elif st.session_state.page == "Rooms":

    st.header("🛏️ " + T["room_heading"])

    for i, room in enumerate(ROOMS):

        name = room["kn"] if kn else room["name"]
        description = room["desc_kn"] if kn else room["desc"]

        with st.container(border=True):

            col1, col2 = st.columns([1, 2])

            with col1:
                st.image(
                    ROOM_IMAGES[i],
                    use_container_width=True
                )

            with col2:
                st.subheader(name)
                st.write(description)
                st.write(
                    f"💰 {T['price']}: **₹{room['price']} / night**"
                )

                if st.button(
                    "✅ " + T["select"],
                    key=f"room_{i}",
                    use_container_width=True
                ):
                    st.session_state.selected_room = room["name"]
                    st.success(T["selected"] + ": " + name)

    if st.session_state.selected_room:

        selected_room_data = next(
            r for r in ROOMS
            if r["name"] == st.session_state.selected_room
        )

        st.divider()
        st.subheader(T["room_cart"])

        st.write(
            selected_room_data["kn"] if kn
            else selected_room_data["name"]
        )

        st.metric(
            T["total"],
            f"₹{selected_room_data['price']} / night"
        )

        st.info(T["contact"])

# ==========================================
# HOME PAGE
# ==========================================

else:

    st.header("🏡 " + T["welcome"])

    st.image(
        "https://images.unsplash.com/photo-1449158743715-0a90ebb6d2d8",
        use_container_width=True
    )

    st.write(T["subtitle"])

    st.subheader("🍛 " + T["food"])
    st.write(
        "Discover traditional and famous foods of " + display_city
        if not kn else
        display_city + " ನಗರದ ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳನ್ನು ಅನ್ವೇಷಿಸಿ."
    )

    st.subheader("🌄 " + T["places"])
    st.write(
        "Find beautiful tourist attractions and their approximate distances."
        if not kn else
        "ಸುಂದರ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳು ಮತ್ತು ಅವುಗಳ ಅಂದಾಜು ದೂರವನ್ನು ತಿಳಿಯಿರಿ."
    )

    st.subheader("🛏️ " + T["rooms"])
    st.write(
        "Choose a comfortable room for your stay."
        if not kn else
        "ನಿಮ್ಮ ವಾಸ್ತವ್ಯಕ್ಕಾಗಿ ಆರಾಮದಾಯಕ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "🏡 OUR STAYCATION | Explore • Taste • Stay"
)

st.caption(T["about"])
        
