
import streamlit as st
from streamlit_geolocation import streamlit_geolocation
from geopy.geocoders import Nominatim

# ==========================================
# OUR STAYCATION
# ==========================================

st.set_page_config(
    page_title="Our Staycation",
    page_icon="🏡",
    layout="wide"
)

# ==========================================
# LANGUAGE SETTINGS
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
        "description": "Explore famous food, tourist attractions and comfortable homestays.",
        "select": "Select",
        "details": "View Details",
        "price": "Price",
        "back": "⬅ Back to Home",
        "selected": "Your Selections",
        "food_selected": "Selected Food",
        "room_selected": "Selected Room",
        "permission": "Please allow location access in your browser.",
        "location_error": "Location could not be detected. Please select your city.",
        "location_found": "Your detected location",
        "not_available": "This city is not in our current database.",
        "footer": "Discover. Explore. Stay.",
        "room_info": "Room Details",
        "food_info": "Food Details",
        "place_info": "Place Details",
        "confirm": "Confirm Selection",
        "success": "Your selection has been saved!",
        "choose_food": "Choose this Food",
        "choose_room": "Choose this Room",
        "select_city": "Selected City"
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
        "select": "ಆಯ್ಕೆಮಾಡಿ",
        "details": "ವಿವರಗಳನ್ನು ವೀಕ್ಷಿಸಿ",
        "price": "ಬೆಲೆ",
        "back": "⬅ ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "selected": "ನಿಮ್ಮ ಆಯ್ಕೆಗಳು",
        "food_selected": "ಆಯ್ಕೆ ಮಾಡಿದ ಆಹಾರ",
        "room_selected": "ಆಯ್ಕೆ ಮಾಡಿದ ಕೊಠಡಿ",
        "permission": "ದಯವಿಟ್ಟು ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಸ್ಥಳ ಅನುಮತಿಯನ್ನು ನೀಡಿ.",
        "location_error": "ಸ್ಥಳ ಪತ್ತೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "location_found": "ನಿಮ್ಮ ಪತ್ತೆಯಾದ ಸ್ಥಳ",
        "not_available": "ಈ ನಗರವು ಪ್ರಸ್ತುತ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲ.",
        "footer": "ಅನ್ವೇಷಿಸಿ. ಸುತ್ತಾಡಿ. ತಂಗಿರಿ.",
        "room_info": "ಕೊಠಡಿಯ ವಿವರಗಳು",
        "food_info": "ಆಹಾರದ ವಿವರಗಳು",
        "place_info": "ಸ್ಥಳದ ವಿವರಗಳು",
        "confirm": "ಆಯ್ಕೆಯನ್ನು ಖಚಿತಪಡಿಸಿ",
        "success": "ನಿಮ್ಮ ಆಯ್ಕೆಯನ್ನು ಉಳಿಸಲಾಗಿದೆ!",
        "choose_food": "ಈ ಆಹಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "choose_room": "ಈ ಕೊಠಡಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "select_city": "ಆಯ್ಕೆ ಮಾಡಿದ ನಗರ"
    }
}

# ==========================================
# DATABASE HELPERS
# ==========================================

def food(name, kn, description, photo, price="See local menu"):
    return {
        "name": name,
        "kn": kn,
        "description": description,
        "price": price,
        "image": "https://loremflickr.com/900/600/" + photo
    }

def place(name, kn, description, photo):
    return {
        "name": name,
        "kn": kn,
        "description": description,
        "image": "https://loremflickr.com/900/600/" + photo
    }

# ==========================================
# SIX CITY DATABASE
# ==========================================

DATA = {

"Bengaluru": {
"food": [
food("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", "Crispy dosa with potato masala.", "masala,dosa"),
food("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", "Soft idli served with crispy vada.", "idli,vada"),
food("Donne Biryani", "ದೊನ್ನೆ ಬಿರಿಯಾನಿ", "Popular Bengaluru-style biryani.", "biryani"),
food("Chow Chow Bath", "ಚೌ ಚೌ ಬಾತ್", "A combination of khara bath and kesari bath.", "south,indian,breakfast"),
food("Benne Masala Dosa", "ಬೆಣ್ಣೆ ಮಸಾಲೆ ದೋಸೆ", "Dosa prepared with butter.", "butter,dosa"),
food("Filter Coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ", "Traditional South Indian coffee.", "filter,coffee")
],
"places": [
place("Lalbagh Garden", "ಲಾಲ್‌ಬಾಗ್ ಉದ್ಯಾನ", "Famous botanical garden.", "lalbagh,bangalore"),
place("Cubbon Park", "ಕಬ್ಬನ್ ಪಾರ್ಕ್", "Beautiful green park.", "cubbon,park,bangalore"),
place("Bangalore Palace", "ಬೆಂಗಳೂರು ಅರಮನೆ", "Historic royal palace.", "bangalore,palace"),
place("ISKCON Temple", "ಇಸ್ಕಾನ್ ದೇವಸ್ಥಾನ", "Popular Krishna temple.", "iskcon,bangalore"),
place("Vidhana Soudha", "ವಿಧಾನಸೌಧ", "Iconic government building.", "vidhana,soudha"),
place("Visvesvaraya Museum", "ವಿಶ್ವೇಶ್ವರಯ್ಯ ವಸ್ತುಸಂಗ್ರಹಾಲಯ", "Science and technology museum.", "science,museum,bangalore")
]
},

"Mysuru": {
"food": [
food("Mysore Pak", "ಮೈಸೂರು ಪಾಕ್", "Famous traditional Mysuru sweet.", "mysore,pak"),
food("Mysore Masala Dosa", "ಮೈಸೂರು ಮಸಾಲೆ ದೋಸೆ", "Popular Mysuru-style dosa.", "masala,dosa"),
food("Mysore Bonda", "ಮೈಸೂರು ಬೋಂಡಾ", "Popular crispy snack.", "mysore,bonda"),
food("Bisibele Bath", "ಬಿಸಿಬೇಳೆ ಬಾತ್", "Rice and lentil Karnataka dish.", "bisibele,bath"),
food("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional finger millet food.", "ragi,mudde"),
food("Chiroti", "ಚಿರೋಟಿ", "Traditional layered sweet.", "chiroti,sweet")
],
"places": [
place("Mysore Palace", "ಮೈಸೂರು ಅರಮನೆ", "Famous royal palace.", "mysore,palace"),
place("Chamundi Hills", "ಚಾಮುಂಡಿ ಬೆಟ್ಟ", "Hilltop temple and scenic views.", "chamundi,hills"),
place("Mysore Zoo", "ಮೈಸೂರು ಮೃಗಾಲಯ", "Popular zoological garden.", "mysore,zoo"),
place("Brindavan Gardens", "ಬೃಂದಾವನ ಉದ್ಯಾನ", "Beautiful gardens and fountains.", "brindavan,gardens"),
place("St. Philomena's Church", "ಸೇಂಟ್ ಫಿಲೋಮಿನಾ ಚರ್ಚ್", "Historic church with beautiful architecture.", "philomena,church"),
place("Sand Sculpture Museum", "ಮರಳು ಶಿಲ್ಪ ವಸ್ತುಸಂಗ್ರಹಾಲಯ", "Creative sand sculpture displays.", "sand,sculpture,museum")
]
},

"Madikeri": {
"food": [
food("Coorg Pandi Curry", "ಕೊಡಗಿನ ಪಾಂಡಿ ಕರಿ", "Traditional Kodava pork curry.", "coorg,pandi,curry"),
food("Kadambuttu", "ಕಡಂಬುಟ್ಟು", "Traditional steamed rice dumplings.", "kadambuttu"),
food("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Rice-based traditional flatbread.", "akki,rotti"),
food("Noolputtu", "ನೂಲ್ಪುಟ್ಟು", "Traditional rice noodle dish.", "rice,noodles"),
food("Bamboo Shoot Curry", "ಬಿದಿರಿನ ಮೊಳಕೆ ಸಾರು", "Regional bamboo shoot curry.", "bamboo,shoot,curry"),
food("Coorg Coffee", "ಕೊಡಗಿನ ಕಾಫಿ", "Famous locally grown coffee.", "coorg,coffee")
],
"places": [
place("Abbey Falls", "ಅಬ್ಬೆ ಜಲಪಾತ", "Beautiful waterfall surrounded by greenery.", "abbey,falls,coorg"),
place("Raja's Seat", "ರಾಜಾಸೀಟ್", "Scenic sunset viewpoint.", "rajas,seat,coorg"),
place("Madikeri Fort", "ಮಡಿಕೇರಿ ಕೋಟೆ", "Historic fort in Madikeri.", "madikeri,fort"),
place("Omkareshwara Temple", "ಓಂಕಾರೇಶ್ವರ ದೇವಸ್ಥಾನ", "Historic temple with unique architecture.", "omkareshwara,temple"),
place("Mandalpatti", "ಮಂಡಲ್‌ಪಟ್ಟಿ", "Hilltop viewpoint with beautiful scenery.", "mandalpatti,coorg"),
place("Dubare", "ದುಬಾರೆ", "Nature and river-side destination.", "dubare,coorg")
]
},

"Ramanagara": {
"food": [
food("Bidadi Thatte Idli", "ಬಿಡದಿ ತಟ್ಟೆ ಇಡ್ಲಿ", "Large and soft traditional idli.", "thatte,idli"),
food("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional finger millet food.", "ragi,mudde"),
food("Ragi Rotti", "ರಾಗಿ ರೊಟ್ಟಿ", "Traditional millet flatbread.", "ragi,roti"),
food("Holige", "ಹೋಳಿಗೆ", "Sweet stuffed traditional flatbread.", "holige,obbattu"),
food("Masala Dosa", "ಮಸಾಲೆ ದೋಸೆ", "Crispy South Indian dosa.", "masala,dosa"),
food("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Traditional rice flatbread.", "akki,rotti")
],
"places": [
place("Ramadevara Betta", "ರಾಮದೇವರ ಬೆಟ್ಟ", "Famous rocky hill and nature destination.", "ramadevara,betta"),
place("Janapada Loka", "ಜನಪದ ಲೋಕ", "Museum showcasing Karnataka folk culture.", "janapada,loka"),
place("Kanva Dam", "ಕಣ್ವ ಅಣೆಕಟ್ಟು", "Scenic reservoir surrounded by nature.", "kanva,dam"),
place("Manchanabele Dam", "ಮಂಚನಬೆಲೆ ಅಣೆಕಟ್ಟು", "Beautiful reservoir near Ramanagara.", "manchanabele,dam"),
place("Channapatna", "ಚನ್ನಪಟ್ಟಣ", "Famous for colourful wooden toys.", "channapatna,toys"),
place("Sangama and Mekedatu", "ಸಂಗಮ ಮತ್ತು ಮೇಕೆದಾಟು", "Beautiful river confluence and natural scenery.", "mekedatu,sangama")
]
},

"Pavagada": {
"food": [
food("Ragi Mudde", "ರಾಗಿ ಮುದ್ದೆ", "Traditional millet-based Karnataka dish.", "ragi,mudde"),
food("Jolada Rotti", "ಜೋಳದ ರೊಟ್ಟಿ", "Traditional sorghum flatbread.", "jolada,rotti"),
food("Ennegayi", "ಎಣ್ಣೆಗಾಯಿ", "Stuffed brinjal curry.", "ennegayi,curry"),
food("Bisi Bele Bath", "ಬಿಸಿಬೇಳೆ ಬಾತ್", "Rice and lentil Karnataka dish.", "bisibele,bath"),
food("Idli Vada", "ಇಡ್ಲಿ ವಡೆ", "Popular South Indian breakfast.", "idli,vada"),
food("Holige", "ಹೋಳಿಗೆ", "Traditional sweet flatbread.", "holige,obbattu")
],
"places": [
place("Pavagada Fort", "ಪಾವಗಡ ಕೋಟೆ", "Historic fort in Pavagada.", "pavagada,fort"),
place("Shani Mahatma Temple", "ಶನಿ ಮಹಾತ್ಮ ದೇವಸ್ಥಾನ", "Temple in the Pavagada region.", "shani,temple"),
place("Nidagal Fort", "ನಿಡಗಲ್ ಕೋಟೆ", "Historic fort and hill destination.", "nidagal,fort"),
place("Madhugiri Fort", "ಮಧುಗಿರಿ ಕೋಟೆ", "Famous hill fort near Pavagada.", "madhugiri,fort"),
place("Jayamangali Reserve", "ಜಯಮಂಗಲಿ ಮೀಸಲು ಪ್ರದೇಶ", "Wildlife and natural landscape near Madhugiri.", "blackbuck,wildlife"),
place("Nagalamadike Temple", "ನಾಗಲಮಡಿಕೆ ದೇವಸ್ಥಾನ", "Religious destination in the Pavagada region.", "subramanya,temple")
]
},

"Shivamogga": {
"food": [
food("Akki Rotti", "ಅಕ್ಕಿ ರೊಟ್ಟಿ", "Traditional rice flatbread.", "akki,rotti"),
food("Patrode", "ಪತ್ರೊಡೆ", "Traditional colocasia leaf dish.", "patrode"),
food("Kadubu", "ಕಡುಬು", "Traditional steamed food.", "kadubu"),
food("Neer Dosa", "ನೀರು ದೋಸೆ", "Soft thin rice dosa.", "neer,dosa"),
food("Appe Midi Pickle", "ಅಪ್ಪೆ ಮಿಡಿ ಉಪ್ಪಿನಕಾಯಿ", "Traditional tender mango pickle.", "mango,pickle"),
food("Malnad Thambli", "ಮಲೆನಾಡು ತಂಬುಳಿ", "Traditional yogurt-based dish.", "thambli,food")
],
"places": [
place("Jog Falls", "ಜೋಗ ಜಲಪಾತ", "One of Karnataka's famous waterfalls.", "jog,falls"),
place("Sakrebailu Elephant Camp", "ಸಕ್ರೆಬೈಲು ಆನೆ ಶಿಬಿರ", "Forest elephant camp near Shivamogga.", "sakrebailu,elephant"),
place("Gajanur Dam", "ಗಾಜನೂರು ಅಣೆಕಟ್ಟು", "Scenic dam near Shivamogga.", "gajanur,dam"),
place("Shivappa Nayaka Palace", "ಶಿವಪ್ಪ ನಾಯಕ ಅರಮನೆ", "Historic palace and museum.", "shivappa,nayaka,palace"),
place("Kundadri Hills", "ಕುಂದಾದ್ರಿ ಬೆಟ್ಟ", "Scenic hill destination.", "kundadri,hills"),
place("Agumbe", "ಆಗುಂಬೆ", "Beautiful rainforest and sunset destination.", "agumbe,western,ghats")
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
"price": "₹1,500 / night",
"description": "Comfortable room with modern facilities.",
"image": "https://loremflickr.com/900/600/hotel,bedroom"
},
{
"name": "Mountain View Room",
"kn": "ಪರ್ವತ ನೋಟದ ಕೊಠಡಿ",
"price": "₹2,000 / night",
"description": "Enjoy a peaceful mountain view.",
"image": "https://loremflickr.com/900/600/mountain,hotel,room"
},
{
"name": "Luxury Suite",
"kn": "ಐಷಾರಾಮಿ ಸೂಟ್",
"price": "₹3,000 / night",
"description": "Spacious and elegant accommodation.",
"image": "https://loremflickr.com/900/600/luxury,hotel,bedroom"
},
{
"name": "Nature Cottage",
"kn": "ಪ್ರಕೃತಿ ಕಾಟೇಜ್",
"price": "₹2,500 / night",
"description": "Peaceful cottage surrounded by nature.",
"image": "https://loremflickr.com/900/600/wooden,cottage"
},
{
"name": "Family Room",
"kn": "ಕುಟುಂಬ ಕೊಠಡಿ",
"price": "₹2,800 / night",
"description": "Comfortable room for families.",
"image": "https://loremflickr.com/900/600/family,hotel,room"
},
{
"name": "Garden View Room",
"kn": "ಉದ್ಯಾನ ನೋಟದ ಕೊಠಡಿ",
"price": "₹1,800 / night",
"description": "Relax with a beautiful garden view.",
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
city = st.session_state.city

def display_name(item):
    if language == "Kannada":
        return item["kn"]
    return item["name"]

def go_home():
    st.session_state.page = "home"
    st.rerun()

def show_back():
    if st.button(t["back"], key="back_button"):
        go_home()

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: #f7f8f2;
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
h2, h3 {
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
# HEADER AND LANGUAGE
# ==========================================

st.markdown(
    '<p class="main-title">🏡 Our Staycation</p>',
    unsafe_allow_html=True
)

st.markdown(
    f'<p class="subtitle">{t["tagline"]}</p>',
    unsafe_allow_html=True
)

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

    if st.button(t["detect"]):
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
                    )

                    if detected_city:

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
                            st.success(
                                t["location_found"] + ": " + matched_city
                            )
                            st.session_state.detect = False
                            st.rerun()
                        else:
                            st.warning(t["not_available"])
                    else:
                        st.warning(t["location_error"])

        except Exception:
            st.warning(t["location_error"])

    # CITY SELECTOR

    st.markdown("### 🏙️ " + t["city"])

    cities = [
        "Bengaluru",
        "Mysuru",
        "Madikeri",
        "Ramanagara",
        "Pavagada",
        "Shivamogga"
    ]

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

    st.divider()

    # ======================================
    # ROOMS SECTION
    # ======================================

    st.header("🏡 " + t["rooms"])

    cols = st.columns(3)

    for i, item in enumerate(ROOMS):

        with cols[i % 3]:

            st.image(item["image"], use_container_width=True)

            st.subheader(display_name(item))

            if language == "English":
                st.caption(item["description"])

            st.write(t["price"] + ": " + item["price"])

            if st.button(
                t["details"],
                key="room_" + str(i)
            ):
                st.session_state.room = item
                st.session_state.page = "room_details"
                st.rerun()

    # ======================================
    # SELECTED ITEMS
    # ======================================

    st.divider()
    st.header("⭐ " + t["selected"])

    if st.session_state.food:
      
                
