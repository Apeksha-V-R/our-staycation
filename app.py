
import streamlit as st
from streamlit_geolocation import streamlit_geolocation
from geopy.geocoders import Nominatim

# ==========================================
# OUR STAYCATION - COMPLETE APPLICATION
# ==========================================

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# ==========================================
# LANGUAGE DATABASE
# ==========================================

LANG = {
    "English": {
        "welcome": "Welcome to Our Staycation!",
        "tagline": "Discover. Explore. Stay.",
        "language": "Choose Your Language",
        "location": "Discover Your Location",
        "detect": "Detect My Location 📍",
        "city": "Select Your City",
        "food": "Famous Food",
        "places": "Famous Places",
        "rooms": "Explore Rooms",
        "description": "Discover famous food, tourist places and comfortable homestays.",
        "details": "View Details",
        "price": "Price",
        "back": "⬅ Back to Home",
        "selected": "Your Selections",
        "food_selected": "Selected Food",
        "room_selected": "Selected Room",
        "permission": "Allow location permission in your browser.",
        "location_error": "Location not detected. Please select your city manually.",
        "location_found": "Your detected location",
        "not_available": "Sorry, this city is not currently available.",
        "room_info": "Room Details",
        "food_info": "Food Details",
        "place_info": "Place Details",
        "confirm": "Select This",
        "success": "Your selection has been saved!",
        "select_city": "Choose City",
        "no_selection": "No selection yet",
        "footer": "Discover. Explore. Stay."
    },
    "Kannada": {
        "welcome": "Our Staycation ಗೆ ಸ್ವಾಗತ!",
        "tagline": "ಅನ್ವೇಷಿಸಿ. ಸುತ್ತಾಡಿ. ತಂಗಿರಿ.",
        "language": "ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "location": "ನಿಮ್ಮ ಸ್ಥಳವನ್ನು ತಿಳಿಯಿರಿ",
        "detect": "ನನ್ನ ಸ್ಥಳ ಪತ್ತೆಹಚ್ಚಿ 📍",
        "city": "ನಿಮ್ಮ ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "food": "ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳು",
        "places": "ಪ್ರಸಿದ್ಧ ಸ್ಥಳಗಳು",
        "rooms": "ಕೊಠಡಿಗಳನ್ನು ವೀಕ್ಷಿಸಿ",
        "description": "ಪ್ರಸಿದ್ಧ ಆಹಾರಗಳು, ಪ್ರವಾಸಿ ತಾಣಗಳು ಮತ್ತು ವಸತಿ ಸೌಲಭ್ಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "details": "ವಿವರಗಳನ್ನು ವೀಕ್ಷಿಸಿ",
        "price": "ಬೆಲೆ",
        "back": "⬅ ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "selected": "ನಿಮ್ಮ ಆಯ್ಕೆಗಳು",
        "food_selected": "ಆಯ್ಕೆ ಮಾಡಿದ ಆಹಾರ",
        "room_selected": "ಆಯ್ಕೆ ಮಾಡಿದ ಕೊಠಡಿ",
        "permission": "ದಯವಿಟ್ಟು ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಸ್ಥಳ ಅನುಮತಿಯನ್ನು ನೀಡಿ.",
        "location_error": "ಸ್ಥಳ ಪತ್ತೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "location_found": "ನಿಮ್ಮ ಪತ್ತೆಯಾದ ಸ್ಥಳ",
        "not_available": "ಈ ನಗರವು ಲಭ್ಯವಿಲ್ಲ.",
        "room_info": "ಕೊಠಡಿಯ ವಿವರಗಳು",
        "food_info": "ಆಹಾರದ ವಿವರಗಳು",
        "place_info": "ಸ್ಥಳದ ವಿವರಗಳು",
        "confirm": "ಇದನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "success": "ನಿಮ್ಮ ಆಯ್ಕೆಯನ್ನು ಉಳಿಸಲಾಗಿದೆ!",
        "select_city": "ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "no_selection": "ಇನ್ನೂ ಯಾವುದೇ ಆಯ್ಕೆ ಇಲ್ಲ",
        "footer": "ಅನ್ವೇಷಿಸಿ. ಸುತ್ತಾಡಿ. ತಂಗಿರಿ."
    }
}

# ==========================================
# DATA HELPERS
# ==========================================

def make_food(name, kn, description, photo):
    return {
        "name": name,
        "kn": kn,
        "description": description,
        "image": "https://loremflickr.com/900/600/" + photo,
        "price": "See local menu"
    }


def make_place(name, kn, description, photo):
    return {
        "name": name,
        "kn": kn,
        "description": description,
        "image": "https://loremflickr.com/900/600/" + photo
    }


# ==========================================
# CITY DATABASE
# ==========================================

DATA = {
    "Bengaluru": {
        "food": [
            make_food("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", "Crispy dosa with potato masala.", "masala,dosa"),
            make_food("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", "Soft idli with crispy vada.", "idli,vada"),
            make_food("Donne Biryani", "ದೊನ್ನೆ ಬಿರಿಯಾನಿ", "Famous Bengaluru biryani.", "biryani"),
            make_food("Chow Chow Bath", "ಚೌ ಚೌ ಬಾತ್", "Popular Karnataka breakfast.", "south,indian,breakfast"),
            make_food("Benne Dosa", "ಬೆಣ್ಣೆ ದೋಸೆ", "Butter dosa with chutney.", "butter,dosa"),
            make_food("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", "Traditional South Indian coffee.", "filter,coffee")
        ],
        "places": [
            make_place("Lalbagh Garden", "ಲಾಲ್‌ಬಾಗ್ ಉದ್ಯಾನ", "Beautiful botanical garden.", "lalbagh,bangalore"),
            make_place("Cubbon Park", "ಕಬ್ಬನ್ ಪಾರ್ಕ್", "Green park in the city.", "cubbon,park"),
            make_place("Bangalore Palace", "ಬೆಂಗಳೂರು ಅರಮನೆ", "Historic royal palace.", "bangalore,palace"),
            make_place("ISKCON Temple", "ಇಸ್ಕಾನ್ ದೇವಸ್ಥಾನ", "Famous Krishna temple.", "iskcon,temple"),
            make_place("Vidhana Soudha", "ವಿಧಾನಸೌಧ", "Iconic government building.", "vidhana,soudha"),
            make_place("Visvesvaraya Museum", "ವಿಶ್ವೇಶ್ವರಯ್ಯ ವಸ್ತುಸಂಗ್ರಹಾಲಯ", "Science and technology museum.", "science,museum")
        ]
    },

    "Mysuru": {
        "food": [
            make_food("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", "Famous traditional sweet.", "mysore,pak"),
            make_food("Mysore Masala Dosa", "ಮೈಸೂರು ಮಸಾಲೆ ದೋಸೆ", "Popular Mysuru dosa.", "masala,dosa"),
            make_food("Mysore Bonda", "ಮೈಸೂರು ಬೋಂಡಾ", "Crispy traditional snack.", "mysore,bonda"),
            make_food("Bisibele Bath", "ಬಿಸಿಬೇಳೆ ಬಾತ್", "Rice and lentil dish.", "bisibele,bath"),
            make_food("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional millet food.", "ragi,mudde"),
            make_food("Chiroti", "ಚಿರೋಟಿ", "Traditional layered sweet.", "chiroti,sweet")
        ],
        "places": [
            make_place("Mysore Palace", "ಮೈಸೂರು ಅರಮನೆ", "Famous royal palace.", "mysore,palace"),
            make_place("Chamundi Hills", "ಚಾಮುಂಡಿ ಬೆಟ್ಟ", "Hilltop temple and views.", "chamundi,hills"),
            make_place("Mysore Zoo", "ಮೈಸೂರು ಮೃಗಾಲಯ", "Popular zoological garden.", "mysore,zoo"),
            make_place("Brindavan Gardens", "ಬೃಂದಾವನ ಉದ್ಯಾನ", "Beautiful gardens and fountains.", "brindavan,gardens"),
            make_place("St Philomena Church", "ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್", "Historic church.", "philomena,church"),
            make_place("Sand Sculpture Museum", "ಮರಳು ಶಿಲ್ಪ ವಸ್ತುಸಂಗ್ರಹಾಲಯ", "Creative sand sculptures.", "sand,sculpture,museum")
        ]
    },

    "Madikeri": {
        "food": [
            make_food("Coorg Pandi Curry", "ಕೊಡಗಿನ ಪಾಂಡಿ ಕರಿ", "Traditional Kodava curry.", "coorg,pandi,curry"),
            make_food("Kadambuttu", "ಕಡಂಬುಟ್ಟು", "Steamed rice dumplings.", "kadambuttu"),
            make_food("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Traditional rice flatbread.", "akki,rotti"),
            make_food("Noolputtu", "ನೂಲ್ಪುಟ್ಟು", "Traditional rice noodles.", "rice,noodles"),
            make_food("Bamboo Shoot Curry", "ಬಿದಿರಿನ ಮೊಳಕೆ ಸಾರು", "Regional bamboo shoot curry.", "bamboo,shoot,curry"),
            make_food("Coorg Coffee", "ಕೊಡಗಿನ ಕಾಫಿ", "Famous local coffee.", "coorg,coffee")
        ],
        "places": [
            make_place("Abbey Falls", "ಅಬ್ಬೆ ಜಲಪಾತ", "Beautiful waterfall.", "abbey,falls,coorg"),
            make_place("Raja's Seat", "ರಾಜಾಸೀಟ್", "Scenic sunset viewpoint.", "rajas,seat,coorg"),
            make_place("Madikeri Fort", "ಮಡಿಕೇರಿ ಕೋಟೆ", "Historic fort.", "madikeri,fort"),
            make_place("Omkareshwara Temple", "ಓಂಕಾರೇಶ್ವರ ದೇವಸ್ಥಾನ", "Historic temple.", "omkareshwara,temple"),
            make_place("Mandalpatti", "ಮಂಡಲ್‌ಪಟ್ಟಿ", "Beautiful hilltop viewpoint.", "mandalpatti,coorg"),
            make_place("Dubare", "ದುಬಾರೆ", "Nature destination.", "dubare,coorg")
        ]
    },

    "Ramanagara": {
        "food": [
            make_food("Bidadi Thatte Idli", "ಬಿಡದಿ ತಟ್ಟೆ ಇಡ್ಲಿ", "Soft and large idli.", "thatte,idli"),
            make_food("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional millet dish.", "ragi,mudde"),
            make_food("Ragi Rotti", "ರಾಗಿ ರೊಟ್ಟಿ", "Traditional millet flatbread.", "ragi,roti"),
            make_food("Holige", "ಹೋಳಿಗೆ", "Sweet stuffed flatbread.", "holige,obbattu"),
            make_food("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", "Crispy South Indian dosa.", "masala,dosa"),
            make_food("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Traditional rice flatbread.", "akki,roti")
        ],
        "places": [
            make_place("Ramadevara Betta", "ರಾಮದೇವರ ಬೆಟ್ಟ", "Famous rocky hill.", "ramadevara,betta"),
            make_place("Janapada Loka", "ಜನಪದ ಲೋಕ", "Karnataka folk culture museum.", "janapada,loka"),
            make_place("Kanva Dam", "ಕಣ್ವ ಅಣೆಕಟ್ಟು", "Scenic reservoir.", "kanva,dam"),
            make_place("Manchanabele Dam", "ಮಂಚನಬೆಲೆ ಅಣೆಕಟ್ಟು", "Beautiful reservoir.", "manchanabele,dam"),
            make_place("Channapatna", "ಚನ್ನಪಟ್ಟಣ", "Famous wooden toys town.", "channapatna,toys"),
            make_place("Sangama and Mekedatu", "ಸಂಗಮ ಮತ್ತು ಮೇಕೆದಾಟು", "Beautiful river destination.", "mekedatu,sangama")
        ]
    },

    "Pavagada": {
        "food": [
            make_food("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional millet food.", "ragi,mudde"),
            make_food("Jolada Rotti", "ಜೋಳದ ರೊಟ್ಟಿ", "Traditional sorghum flatbread.", "jolada,roti"),
            make_food("Ennegayi", "ಎಣ್ಣೆಗಾಯಿ", "Stuffed brinjal curry.", "ennegayi,curry"),
            make_food("Bisi Bele Bath", "ಬಿಸಿಬೇಳೆ ಬಾತ್", "Rice and lentil dish.", "bisibele,bath"),
            make_food("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", "South Indian breakfast.", "idli,vada"),
            make_food("Holige", "ಹೋಳಿಗೆ", "Traditional sweet.", "holige,obbattu")
        ],
        "places": [
            make_place("Pavagada Fort", "ಪಾವಗಡ ಕೋಟೆ", "Historic fort.", "pavagada,fort"),
            make_place("Shani Mahatma Temple", "ಶನಿ ಮಹಾತ್ಮ ದೇವಸ್ಥಾನ", "Famous regional temple.", "shani,temple"),
            make_place("Nidagal Fort", "ನಿಡಗಲ್ ಕೋಟೆ", "Historic hill fort.", "nidagal,fort"),
            make_place("Madhugiri Fort", "ಮಧುಗಿರಿ ಕೋಟೆ", "Famous hill fort.", "madhugiri,fort"),
            make_place("Jayamangali Reserve", "ಜಯಮಂಗಲಿ ಮೀಸಲು ಪ್ರದೇಶ", "Natural wildlife area.", "blackbuck,wildlife"),
            make_place("Nagalamadike Temple", "ನಾಗಲಮಡಿಕೆ ದೇವಸ್ಥಾನ", "Regional temple.", "subramanya,temple")
        ]
    },

    "Shivamogga": {
        "food": [
            make_food("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Traditional rice flatbread.", "akki,roti"),
            make_food("Patrode", "ಪತ್ರೊಡೆ", "Traditional colocasia leaf dish.", "patrode"),
            make_food("Kadubu", "ಕಡುಬು", "Traditional steamed food.", "kadubu"),
            make_food("Neer Dosa", "ನೀರು ದೋಸೆ", "Soft thin rice dosa.", "neer,dosa"),
            make_food("Appe Midi Pickle", "ಅಪ್ಪೆ ಮಿಡಿ ಉಪ್ಪಿನಕಾಯಿ", "Traditional mango pickle.", "mango,pickle"),
            make_food("Malnad Thambli", "ಮಲೆನಾಡು ತಂಬುಳಿ", "Traditional yogurt dish.", "thambli,food")
        ],
        "places": [
            make_place("Jog Falls", "ಜೋಗ ಜಲಪಾತ", "Famous Karnataka waterfall.", "jog,falls"),
            make_place("Sakrebailu Elephant Camp", "ಸಕ್ರೆಬೈಲು ಆನೆ ಶಿಬಿರ", "Elephant camp.", "sakrebailu,elephant"),
            make_place("Gajanur Dam", "ಗಾಜನೂರು ಅಣೆಕಟ್ಟು", "Scenic dam.", "gajanur,dam"),
            make_place("Shivappa Nayaka Palace", "ಶಿವಪ್ಪ ನಾಯಕ ಅರಮನೆ", "Historic palace and museum.", "shivappa,nayaka,palace"),
            make_place("Kundadri Hills", "ಕುಂದಾದ್ರಿ ಬೆಟ್ಟ", "Beautiful hill destination.", "kundadri,hills"),
            make_place("Agumbe", "ಆಗುಂಬೆ", "Rainforest and sunset destination.", "agumbe,western,ghats")
        ]
    }
}

# ==========================================
# ROOM DATABASE
# ==========================================

ROOMS = [
    {
        "name": "Deluxe Room",
        "kn": "ಡಿಲಕ್ಸ್ ಕೊಠಡಿ",
        "description": "Comfortable room with modern facilities.",
        "price": "₹1,500 / night",
        "image": "https://loremflickr.com/900/600/hotel,bedroom"
    },
    {
        "name": "Mountain View Room",
        "kn": "ಪರ್ವತ ನೋಟದ ಕೊಠಡಿ",
        "description": "Enjoy a peaceful mountain view.",
        "price": "₹2,000 / night",
        "image": "https://loremflickr.com/900/600/mountain,hotel,room"
    },
    {
        "name": "Luxury Suite",
        "kn": "ಐಷಾರಾಮಿ ಸೂಟ್",
        "description": "Spacious and elegant accommodation.",
        "price": "₹3,000 / night",
        "image": "https://loremflickr.com/900/600/luxury,hotel,bedroom"
    },
    {
        "name": "Nature Cottage",
        "kn": "ಪ್ರಕೃತಿ ಕಾಟೇಜ್",
        "description": "Peaceful cottage surrounded by nature.",
        "price": "₹2,500 / night",
        "image": "https://loremflickr.com/900/600/wooden,cottage"
    },
    {
        "name": "Family Room",
        "kn": "ಕುಟುಂಬ ಕೊಠಡಿ",
        "description": "Comfortable accommodation for families.",
        "price": "₹2,800 / night",
        "image": "https://loremflickr.com/900/600/family,hotel,room"
    },
    {
        "name": "Garden View Room",
        "kn": "ಉದ್ಯಾನ ನೋಟದ ಕೊಠಡಿ",
        "description": "Relax with a beautiful garden view.",
        "price": "₹1,800 / night",
        "image": "https://loremflickr.com/900/600/garden,hotel,room"
    }
]

# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "language": "English",
    "page": "home",
    "city": "Bengaluru",
    "food": None,
    "room": None,
    "place": None,
    "detect": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

language = st.session_state.language
t = LANG[language]


def display_name(item):
    return item["kn"] if language == "Kannada" else item["name"]


def go_home():
    st.session_state.page = "home"
    st.rerun()


def show_back():
    if st.button(t["back"], key="back"):
        go_home()


# ==========================================
# APP DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #f7f8f2;
}
.main-title {
    text-align: center;
    color: #24583b;
    font-size: 43px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #687b68;
    font-size: 18px;
}
h1, h2, h3 {
    color: #285b40;
}
div.stButton > button {
    background-color: #286044;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 42px;
    width: 100%;
}
div.stButton > button:hover {
    background-color: #17452c;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<p class="main-title">🏡 Our Staycation</p>',
    unsafe_allow_html=True
)

st.markdown(
    f'<p class="subtitle">{t["tagline"]}</p>',
    unsafe_allow_html=True
)

# ==========================================
# LANGUAGE SELECTION
# ==========================================

st.markdown("### 🌐 " + t["language"])

new_language = st.radio(
    "Language",
    ["English", "Kannada"],
    index=0 if language == "English" else 1,
    horizontal=True,
    label_visibility="collapsed"
)

if new_language != language:
    st.session_state.language = new_language
    st.rerun()

language = st.session_state.language
t = LANG[language]

st.divider()

# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "home":

    st.title(t["welcome"])
    st.write(t["description"])

    # LOCATION DETECTION

    st.markdown("## 📍 " + t["location"])

    if st.button(t["detect"], key="detect_location"):
        st.session_state.detect = True

    if st.session_state.detect:

        st.info(t["permission"])

        try:
            location_data = streamlit_geolocation()

            if location_data and location_data.get("latitude") is not None:

                geolocator = Nominatim(
                    user_agent="our_staycation_app"
                )

                location = geolocator.reverse(
                    str(location_data["latitude"]) + "," +
                    str(location_data["longitude"]),
                    timeout=10
                )

                if location:
                    address = location.raw.get("address", {})

                    detected_city = (
                        address.get("city")
                        or address.get("town")
                        or address.get("municipality")
                        or address.get("county")
                        or ""
                    )

                    city_text = detected_city.lower()

                    city_mapping = {
                        "bengaluru": "Bengaluru",
                        "bangalore": "Bengaluru",
                        "mysuru": "Mysuru",
                        "mysore": "Mysuru",
                        "madikeri": "Madikeri",
                        "coorg": "Madikeri",
                        "ramanagara": "Ramanagara",
                        "pavagada": "Pavagada",
                        "shivamogga": "Shivamogga",
                        "shimoga": "Shivamogga"
                    }

                    matched_city = None

                    for key, value in city_mapping.items():
                        if key in city_text:
                            matched_city = value
                            break

                    if matched_city:
                        st.session_state.city = matched_city
                        st.session_state.detect = False
                        st.success(t["location_found"] + ": " + matched_city)
                        st.rerun()
                    else:
                        st.warning(t["not_available"])
                        st.session_state.detect = False

                else:
                    st.warning(t["location_error"])
                    st.session_state.detect = False

        except Exception:
            st.warning(t["location_error"])
            st.session_state.detect = False

    # CITY SELECTOR

    st.markdown("### 🏙️ " + t["city"])

    cities = list(DATA.keys())

    selected_city = st.selectbox(
        t["select_city"],
        cities,
        index=cities.index(st.session_state.city)
    )

    if selected_city != st.session_state.city:
        st.session_state.city = selected_city
        st.rerun()

    city = st.session_state.city

    st.success("📍 " + city)

    st.divider()

    # ======================================
    # FOOD SECTION
    # ======================================

    st.header("🍽️ " + t["food"])

    food_items = DATA[city]["food"]

    cols = st.columns(3)

    for i, item in enumerate(food_items):

        with cols[i % 3]:

            st.image(item["image"], use_container_width=True)

            st.subheader(display_name(item))

            if language == "English":
                st.caption(item["description"])

            st.write(t["price"] + ": " + item["price"])

            if st.button(
                t["details"],
                key="food_" + str(i)
            ):
                st.session_state.food = item
                st.session_state.page = "food_details"
                st.rerun()

    st.divider()

    # ======================================
    # PLACES SECTION
    # ======================================

    st.header("📍 " + t["places"])

    place_items = DATA[city]["places"]

    cols = st.columns(3)

    for i, item in enumerate(place_items):

        with cols[i % 3]:

            st.image(item["image"], use_container_width=True)

            st.subheader(display_name(item))

            if language == "English":
                st.caption(item["description"])

            if st.button(
                t["details"],
                key="place_" + str(i)
            ):
                st.session_state.place = item
                st.session_state.page = "place_details"
                st.rerun()

    st.divide
