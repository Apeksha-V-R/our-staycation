
import streamlit as st
from streamlit_geolocation import streamlit_geolocation
from geopy.geocoders import Nominatim
from urllib.parse import quote

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# ==========================================
# IMAGE URL GENERATOR
# Each item gets its own food-related image.
# ==========================================

def get_image(tags):
    return "https://loremflickr.com/800/600/" + quote(tags, safe=",")

# ==========================================
# LANGUAGE
# ==========================================

LANG = {
    "English": {
        "welcome": "Discover Your Perfect Staycation",
        "subtitle": "Explore beautiful places, delicious food and comfortable rooms.",
        "city": "Select your city",
        "location": "Detect My Location",
        "food": "Famous Foods",
        "places": "Nearby Places",
        "rooms": "Choose Your Room",
        "price": "Approximate Price",
        "distance": "Approximate Distance",
        "map": "View on Google Maps",
        "menu": "Explore Our Staycation",
        "home": "Home",
        "quantity": "Quantity",
        "total": "Estimated Total",
        "about": "All prices and distances are approximate and may vary.",
        "food_heading": "Taste the Local Specialities",
        "place_heading": "Explore Nearby Attractions",
        "room_heading": "Choose Your Comfortable Room",
        "selected": "Selected",
        "contact": "Contact the homestay for final availability and booking.",
        "night": "per night",
        "plate": "per plate",
        "no_location": "Location unavailable. Please select your city manually.",
        "food_total": "Your Food Selection",
        "room_total": "Your Room Selection"
    },
    "ಕನ್ನಡ": {
        "welcome": "ನಿಮ್ಮ ಸುಂದರ ವಾಸ್ತವ್ಯವನ್ನು ಕಂಡುಕೊಳ್ಳಿ",
        "subtitle": "ಸುಂದರ ಸ್ಥಳಗಳು, ರುಚಿಕರ ಆಹಾರ ಮತ್ತು ಆರಾಮದಾಯಕ ಕೊಠಡಿಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "city": "ನಿಮ್ಮ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "location": "ನನ್ನ ಸ್ಥಳವನ್ನು ಪತ್ತೆಹಚ್ಚಿ",
        "food": "ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳು",
        "places": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳು",
        "rooms": "ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "price": "ಅಂದಾಜು ಬೆಲೆ",
        "distance": "ಅಂದಾಜು ದೂರ",
        "map": "ಗೂಗಲ್ ಮ್ಯಾಪ್‌ನಲ್ಲಿ ನೋಡಿ",
        "menu": "ನಮ್ಮ ಸ್ಟೇಕೇಶನ್ ಅನ್ವೇಷಿಸಿ",
        "home": "ಮುಖಪುಟ",
        "quantity": "ಪ್ರಮಾಣ",
        "total": "ಅಂದಾಜು ಒಟ್ಟು",
        "about": "ಎಲ್ಲಾ ಬೆಲೆಗಳು ಮತ್ತು ದೂರಗಳು ಅಂದಾಜು ಮಾತ್ರ.",
        "food_heading": "ಸ್ಥಳೀಯ ವಿಶೇಷ ಆಹಾರಗಳನ್ನು ಸವಿಯಿರಿ",
        "place_heading": "ಹತ್ತಿರದ ಪ್ರವಾಸಿ ಸ್ಥಳಗಳನ್ನು ಅನ್ವೇಷಿಸಿ",
        "room_heading": "ನಿಮ್ಮ ಆರಾಮದಾಯಕ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "selected": "ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ",
        "contact": "ಬುಕಿಂಗ್‌ಗಾಗಿ ಹೋಂಸ್ಟೇ ಸಂಪರ್ಕಿಸಿ.",
        "night": "ಪ್ರತಿ ರಾತ್ರಿ",
        "plate": "ಪ್ರತಿ ತಟ್ಟೆಗೆ",
        "no_location": "ಸ್ಥಳ ಪತ್ತೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "food_total": "ನಿಮ್ಮ ಆಹಾರದ ಆಯ್ಕೆ",
        "room_total": "ನಿಮ್ಮ ಕೊಠಡಿಯ ಆಯ್ಕೆ"
    }
}

# ==========================================
# CITY FOOD AND PLACE DATA
# Food: English, Kannada, price, image keywords
# Places: English, Kannada, distance, image keywords
# ==========================================

DATA = {
    "Bengaluru": {
        "kn": "ಬೆಂಗಳೂರು",
        "foods": [
            ("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", 80, "masala,dosa"),
            ("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", 50, "idli,vada,sambar"),
            ("Bisi Bele Bath", "ಬಿಸಿ ಬೇಳೆ ಬಾತ್", 90, "bisi,bele,bath"),
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 100, "ragi,mudde,karnataka"),
            ("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", 60, "mysore,pak,sweet"),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", 30, "south,indian,filter,coffee")
        ],
        "places": [
            ("Lalbagh Botanical Garden", "ಲಾಲ್‌ಬಾಗ್ ಉದ್ಯಾನವನ", 4, "lalbagh,botanical,garden"),
            ("Cubbon Park", "ಕಬ್ಬನ್ ಪಾರ್ಕ್", 3, "cubbon,park,bengaluru"),
            ("Bangalore Palace", "ಬೆಂಗಳೂರು ಅರಮನೆ", 5, "bangalore,palace"),
            ("ISKCON Temple", "ಇಸ್ಕಾನ್ ದೇವಸ್ಥಾನ", 8, "iskcon,temple,bangalore"),
            ("Bannerghatta Biological Park", "ಬನ್ನೇರುಘಟ್ಟ ಉದ್ಯಾನವನ", 22, "bannerghatta,national,park"),
            ("Nandi Hills", "ನಂದಿ ಬೆಟ್ಟ", 60, "nandi,hills,karnataka")
        ]
    },

    "Mysuru": {
        "kn": "ಮೈಸೂರು",
        "foods": [
            ("Mysore Masala Dosa", "ಮೈಸೂರು ಮಸಾಲೆ ದೋಸೆ", 90, "mysore,masala,dosa"),
            ("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", 60, "mysore,pak,sweet"),
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 100, "ragi,mudde,karnataka"),
            ("Mysore Bonda", "ಮೈಸೂರು ಬೋಂಡಾ", 50, "mysore,bonda,snack"),
            ("Idli Sambar", "ಇಡ್ಲಿ ಸಾಂಬಾರ್", 50, "idli,sambar"),
            ("Puliyogare", "ಪುಳಿಯೋಗರೆ", 70, "puliyogare,tamarind,rice")
        ],
        "places": [
            ("Mysore Palace", "ಮೈಸೂರು ಅರಮನೆ", 2, "mysore,palace"),
            ("Chamundi Hills", "ಚಾಮುಂಡಿ ಬೆಟ್ಟ", 13, "chamundi,hills,mysore"),
            ("Brindavan Gardens", "ಬೃಂದಾವನ ಉದ್ಯಾನವನ", 22, "brindavan,gardens"),
            ("Mysore Zoo", "ಮೈಸೂರು ಮೃಗಾಲಯ", 3, "mysore,zoo"),
            ("St. Philomena's Church", "ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್", 3, "st,philomena,church,mysore"),
            ("Karanji Lake", "ಕಾರಂಜಿ ಕೆರೆ", 4, "karanji,lake,mysore")
        ]
    },

    "Madikeri": {
        "kn": "ಮಡಿಕೇರಿ",
        "foods": [
            ("Coorg Pandi Curry", "ಕೊಡವ ಪಾಂಡಿ ಕರಿ", 250, "coorg,pandi,curry,pork"),
            ("Kadambuttu", "ಕಡಂಬಟ್ಟು", 100, "kadambuttu,rice,balls"),
            ("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", 80, "akki,roti,karnataka"),
            ("Bamboo Shoot Curry", "ಬಿದಿರು ಮೊಳಕೆ ಕರಿ", 150, "bamboo,shoot,curry"),
            ("Coorg Coffee", "ಕೊಡಗು ಕಾಫಿ", 50, "coorg,coffee,cup"),
            ("Noolputtu", "ನೂಲ್ಪುಟ್ಟು", 100, "noolputtu,string,hoppers")
        ],
        "places": [
            ("Abbey Falls", "ಅಬ್ಬೆ ಜಲಪಾತ", 8, "abbey,falls,coorg"),
            ("Raja's Seat", "ರಾಜಾ ಸೀಟ್", 2, "rajas,seat,madikeri"),
            ("Madikeri Fort", "ಮಡಿಕೇರಿ ಕೋಟೆ", 1, "madikeri,fort"),
            ("Omkareshwara Temple", "ಓಂಕಾರೇಶ್ವರ ದೇವಸ್ಥಾನ", 1, "omkareshwara,temple"),
            ("Mandalpatti View Point", "ಮಂಡಲಪಟ್ಟಿ ವೀಕ್ಷಣಾ ಸ್ಥಳ", 18, "mandalpatti,viewpoint,coorg"),
            ("Dubare Elephant Camp", "ದುಬಾರೆ ಆನೆ ಶಿಬಿರ", 30, "dubare,elephant,camp")
        ]
    },

    "Ramanagara": {
        "kn": "ರಾಮನಗರ",
        "foods": [
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 70, "ragi,mudde,karnataka"),
            ("Thatte Idli", "ತಟ್ಟೆ ಇಡ್ಲಿ", 40, "thatte,idli"),
            ("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", 60, "masala,dosa"),
            ("Bisi Bele Bath", "ಬಿಸಿ ಬೇಳೆ ಬಾತ್", 70, "bisi,bele,bath"),
            ("Mango Pickle Meal", "ಮಾವಿನಕಾಯಿ ಉಪ್ಪಿನಕಾಯಿ ಊಟ", 100, "mango,pickle,indian,meal"),
            ("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", 25, "south,indian,filter,coffee")
        ],
        "places": [
            ("Ramadevara Betta", "ರಾಮದೇವರ ಬೆಟ್ಟ", 4, "ramadevara,betta,ramanagara"),
            ("Janapada Loka", "ಜಾನಪದ ಲೋಕ", 8, "janapada,loka"),
            ("Channapatna Toy Town", "ಚನ್ನಪಟ್ಟಣ ಗೊಂಬೆಗಳ ನಗರ", 15, "channapatna,toys"),
            ("Kanva Reservoir", "ಕಣ್ವ ಜಲಾಶಯ", 13, "kanva,reservoir"),
            ("Savandurga Hills", "ಸಾವನದುರ್ಗ ಬೆಟ್ಟ", 35, "savandurga,hills"),
            ("Mekedatu", "ಮೇಕೆದಾಟು", 45, "mekedatu,karnataka")
        ]
    },

    "Pavagada": {
        "kn": "ಪಾವಗಡ",
        "foods": [
            ("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", 60, "ragi,mudde,karnataka"),
            ("Jowar Roti", "ಜೋಳದ ರೊಟ್ಟಿ", 50, "jowar,roti,bhakri"),
            ("Benne Dosa", "ಬೆಣ್ಣೆ ದೋಸೆ", 70, "benne,dosa,butter"),
            ("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", 40, "idli,vada,sambar"),
            ("Puliyogare", "ಪುಳಿಯೋಗರೆ", 50, "puliyogare,tamarind,rice"),
            ("Curd Rice", "ಮೊಸರನ್ನ", 40, "curd,rice,yogurt")
        ],
        "places": [
            ("Pavagada Fort", "ಪಾವಗಡ ಕೋಟೆ", 2, "pavagada,fort"),
            ("Shani Temple", "ಶನಿ ದೇವಸ್ಥಾನ", 3, "shani,temple,karnataka"),
            ("Madhugiri Fort", "ಮಧುಗಿರಿ ಕೋಟೆ", 35, "madhugiri,fort"),
            ("Penukonda Fort", "ಪೆನುಕೊಂಡ ಕೋಟೆ", 45, "penukonda,fort"),
            ("Jayamangali Blackbuck Reserve", "ಜಯಮಂಗಲಿ ಕೃಷ್ಣಮೃಗ ಅಭಯಾರಣ್ಯ", 35, "blackbuck,wildlife,reserve"),
            ("Yoganarasimha Temple", "ಯೋಗನರಸಿಂಹ ದೇವಸ್ಥಾನ", 12, "yoganarasimha,temple")
        ]
    },

    "Shivamogga": {
        "kn": "ಶಿವಮೊಗ್ಗ",
        "foods": [
            ("Neer Dosa", "ನೀರ್ ದೋಸೆ", 60, "neer,dosa"),
            ("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", 70, "akki,roti,karnataka"),
            ("Kane Fish Fry", "ಕಾಣೆ ಮೀನು ಫ್ರೈ", 220, "kane,fish,fry,indian"),
            ("Mangalore Buns", "ಮಂಗಳೂರು ಬನ್ಸ್", 50, "mangalore,buns,banana"),
            ("Pathrode", "ಪತ್ರೊಡೆ", 80, "pathrode,karnataka"),
            ("Kadubu", "ಕಡುಬು", 60, "kadubu,karnataka,food")
        ],
        "places": [
            ("Jog Falls", "ಜೋಗ ಜಲಪಾತ", 100, "jog,falls,karnataka"),
            ("Sakrebailu Elephant Camp", "ಸಕ್ರೆಬೈಲು ಆನೆ ಶಿಬಿರ", 14, "sakrebailu,elephant,camp"),
            ("Gajanur Dam", "ಗಾಜನೂರು ಅಣೆಕಟ್ಟು", 12, "gajanur,dam"),
            ("Kavaledurga Fort", "ಕವಲೇದುರ್ಗ ಕೋಟೆ", 80, "kavaledurga,fort"),
            ("Tyavarekoppa Lion Safari", "ತ್ಯಾವರೆಕೊಪ್ಪ ಸಿಂಹ ಸಫಾರಿ", 10, "tyavarekoppa,lion,safari"),
            ("Kodachadri Hills", "ಕೊಡಚಾದ್ರಿ ಬೆಟ್ಟ", 115, "kodachadri,hills")
        ]
    }
}

# ==========================================
# ROOMS
# ==========================================

ROOMS = [
    ("Standard Room", "ಸಾಮಾನ್ಯ ಕೊಠಡಿ", 1000,
     "https://images.unsplash.com/photo-1611892440504-42a792e24d32"),
    ("Deluxe Room", "ಡೆಲಕ್ಸ್ ಕೊಠಡಿ", 1800,
     "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace"),
    ("Family Room", "ಕುಟುಂಬ ಕೊಠಡಿ", 2500,
     "https://images.unsplash.com/photo-1590490360182-c33d57733427"),
    ("Premium Room", "ಪ್ರೀಮಿಯಂ ಕೊಠಡಿ", 3200,
     "https://images.unsplash.com/photo-1611892440504-42a792e24d32")
]

# ==========================================
# SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "city" not in st.session_state:
    st.session_state.city = "Bengaluru"

if "food_selection" not in st.session_state:
    st.session_state.food_selection = {}

if "selected_room" not in st.session_state:
    st.session_state.selected_room = None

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
        loc = streamlit_geolocation()

        if loc and loc.get("latitude") is not None:
            geolocator = Nominatim(
                user_agent="our_staycation_app"
            )

            result = geolocator.reverse(
                (loc["latitude"], loc["longitude"]),
                language="en",
                timeout=10
            )

            if result:
                address = result.raw.get("address", {})
                text = " ".join(str(v) for v in address.values()).lower()

                aliases = {
                    "Bengaluru": ["bengaluru", "bangalore"],
                    "Mysuru": ["mysuru", "mysore"],
                    "Madikeri": ["madikeri", "coorg"],
                    "Ramanagara": ["ramanagara", "ramanagaram"],
                    "Pavagada": ["pavagada"],
                    "Shivamogga": ["shivamogga", "shimoga"]
                }

                for city, words in aliases.items():
                    if any(word in text for word in words):
                        return city

    except Exception:
        return None

    return None

# ==========================================
# HOME HEADER
# ==========================================

st.header(T["welcome"])
st.write(T["subtitle"])

if st.button("📍 " + T["location"]):
    detected = detect_city()

    if detected:
        st.session_state.city = detected
        st.success(
            "Detected: " + (
                DATA[detected]["kn"] if kn else detected
            )
        )
    else:
        st.warning(T["no_location"])

city_list = list(DATA.keys())

selected_city = st.selectbox(
    T["city"],
    city_list,
    index=city_list.index(st.session_state.city),
    format_func=lambda c: DATA[c]["kn"] if kn else c
)

st.session_state.city = selected_city
city_data = DATA[selected_city]
display_city = city_data["kn"] if kn else selected_city

st.markdown("### 📍 " + display_city)

st.divider()

# ==========================================
# NAVIGATION
# ==========================================

st.subheader(T["menu"])

c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("🏠 " + T["home"], use_container_width=True):
        st.session_state.page = "Home"

with c2:
    if st.button("🍛 " + T["food"], use_container_width=True):
        st.session_state.page = "Food"

with c3:
    if st.button("🌄 " + T["places"], use_container_width=True):
        st.session_state.page = "Places"

with c4:
    if st.button("🛏️ " + T["rooms"], use_container_width=True):
        st.session_state.page = "Rooms"

st.divider()

# ==========================================
# FOOD PAGE
# ==========================================

if st.session_state.page == "Food":

    st.header("🍛 " + T["food_heading"])
    st.write(display_city)

    for i, food in enumerate(city_data["foods"]):

        english_name, kannada_name, price, tags = food
        name = kannada_name if kn else english_name

        with st.container(border=True):
            image_col, details_col = st.columns([1, 2])

            with image_col:
                st.image(
                    get_image(tags),
                    use_container_width=True
                )

            with details_col:
                st.subheader(name)

                st.write(
                    f"💰 {T['price']}: ₹{price} {T['plate']}"
                )

                key = f"{selected_city}_{english_name}"

                quantity = st.number_input(
                    T["quantity"],
                    min_value=0,
                    max_value=20,
                    value=st.session_state.food_selection.get(key, 0),
                    key="quantity_" + key
                )

                st.session_state.food_selection[key] = quantity

    total = sum(
        food[2] * st.session_state.food_selection.get(
            f"{selected_city}_{food[0]}", 0
        )
        for food in city_data["foods"]
    )

    st.divider()
    st.subheader(T["food_total"])
    st.metric(T["total"], f"₹{total}")

# ==========================================
# PLACES PAGE
# ==========================================

elif st.session_state.page == "Places":

    st.header("🌄 " + T["place_heading"])
    st.write(display_city)

    for place in city_data["places"]:

        english_name, kannada_name, distance, tags = place
        name = kannada_name if kn else english_name

        with st.container(border=True):
            image_col, details_col = st.columns([1, 2])

            with image_col:
                st.image(
                    get_image(tags),
                    use_container_width=True
                )

            with details_col:
                st.subheader(name)

                st.write(
                    f"📏 {T['distance']}: Approximately {distance} km"
                )

                st.caption(
                    "Estimated from city centre. Actual road distance may vary."
                )

                map_url = (
                    "https://www.google.com/maps/search/?api=1&query="
                    + quote(english_name + ", " + selected_city + ", Karnataka")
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

        english_name, kannada_name, price, image_url = room
        name = kannada_name if kn else english_name

        with st.container(border=True):
            image_col, details_col = st.columns([1, 2])

            with image_col:
                st.image(image_url, use_container_width=True)

            with details_col:
                st.subheader(name)
                st.write(
                    f"💰 {T['price']}: ₹{price} {T['night']}"
                )

                if st.button(
                    "✅ " + T["selected"],
                    key="room_button_" + str(i),
                    use_container_width=True
                ):
                    st.session_state.selected_room = english_name

    if st.session_state.selected_room:

        chosen = next(
            r for r in ROOMS
            if r[0] == st.session_state.selected_room
        )

        st.divider()
        st.subheader(T["room_total"])

        st.write(chosen[1] if kn else chosen[0])
        st.metric(T["total"], f"₹{chosen[2]} / night")
        st.info(T["contact"])

# ==========================================
# HOME PAGE
# ==========================================

else:

    st.header("🏡 " + display_city)

    st.image(
        "https://images.unsplash.com/photo-1449158743715-0a90ebb6d2d8",
        use_container_width=True
    )

    st.write(T["subtitle"])

    st.subheader("🍛 " + T["food"])
    st.write(T["food_heading"])

    st.subheader("🌄 " + T["places"])
    st.write(T["place_heading"])

    st.subheader("🛏️ " + T["rooms"])
    st.write(T["room_heading"])

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption("🏡 OUR STAYCATION | Explore • Taste • Stay")
st.caption(T["about"])
