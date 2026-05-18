# import streamlit as st
# import requests

# # ================= PAGE CONFIG =================

# st.set_page_config(
#     page_title="Weather App",
#     page_icon="🌦",
#     layout="centered"
# )

# # ================= CUSTOM CSS =================

# st.markdown("""
# <style>

# body {
#     background-color: #0f1722;
# }

# .main {
#     background-color: #0f1722;
# }

# .title {
#     text-align: center;
#     color: white;
#     font-size: 42px;
#     font-weight: bold;
#     margin-bottom: 30px;
# }

# .weather-box {
#     background-color: #1e293b;
#     padding: 30px;
#     border-radius: 15px;
#     margin-top: 20px;
# }

# .label {
#     color: white;
#     font-size: 22px;
#     font-weight: bold;
# }

# .value {
#     color: #22c55e;
#     font-size: 22px;
# }

# </style>
# """, unsafe_allow_html=True)

# # ================= API =================

# API_KEY = "0b5166d0e9f2ebf1486760302c1a3b20"

# # ================= TITLE =================

# st.markdown(
#     '<div class="title">Weather Forecast Application</div>',
#     unsafe_allow_html=True
# )

# # ================= SELECT BOX =================


# city = st.selectbox(
#     "Select State",
#     (
#         "Andhra Pradesh", "Arunachal Pradesh", "Assam",
#         "Bihar", "Chhattisgarh", "Goa",
#         "Gujarat", "Haryana", "Himachal Pradesh",
#         "Jharkhand", "Karnataka", "Kerala",
#         "Madhya Pradesh", "Maharashtra", "Manipur",
#         "Meghalaya", "Mizoram", "Nagaland",
#         "Odisha", "Punjab", "Rajasthan",
#         "Sikkim", "Tamil Nadu", "Telangana",
#         "Tripura", "Uttarakhand",
#         "Uttar Pradesh", "West Bengal"
#     )
# )

# # ================= BUTTON =================

# if st.button("Search Weather"):

#     url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

#     data = requests.get(url).json()

#     if data["cod"] != 200:
#         st.error(data["message"])

#     else:



#         st.markdown(f"""
# <div class="weather-box">

# <h2 style="color:#38bdf8;">Current Weather Report</h2>

# <p class="label">
# Weather Climate :
# <span class="value">{data["weather"][0]["main"]}</span>
# </p>

# <p class="label">
# Description :
# <span class="value">{data["weather"][0]["description"]}</span>
# </p>

# <p class="label">
# Temperature :
# <span class="value">{data["main"]["temp"]} °C</span>
# </p>

# <p class="label">
# Pressure :
# <span class="value">{data["main"]["pressure"]} hPa</span>
# </p>

# <p class="label">
# Humidity :
# <span class="value">{data["main"]["humidity"]} %</span>
# </p>

# <p class="label">
# Wind Speed :
# <span class="value">{data["wind"]["speed"]} m/s</span>
# </p>

# <p class="label">
# Country :
# <span class="value">{data["sys"]["country"]}</span>
# </p>

# <p class="label">
# Feels Like :
# <span class="value">{data["main"]["feels_like"]} °C</span>
# </p>

# </div>
# """, unsafe_allow_html=True)

# st.markdown('</div>', unsafe_allow_html=True)


import streamlit as st
import requests

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Weather App",
    page_icon="🌦",
    layout="centered"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>

body {
    background-color: #0f1722;
}

.main {
    background-color: #0f1722;
}

.title {
    text-align: center;
    color: white;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 30px;
}

.weather-box {
    background-color: #1e293b;
    padding: 30px;
    border-radius: 15px;
    margin-top: 20px;
}

.info-box {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #334155;
    padding: 15px;
    border-radius: 12px;
    margin-top: 12px;
}

.left-box {
    background-color: #0f172a;
    color: white;
    padding: 12px;
    border-radius: 10px;
    width: 45%;
    text-align: center;
    font-size: 18px;
    font-weight: bold;
}

.right-box {
    background-color: #14532d;
    color: #22c55e;
    padding: 12px;
    border-radius: 10px;
    width: 45%;
    text-align: center;
    font-size: 18px;
    font-weight: bold;
}

.stTextInput input {
    background-color: #1e293b;
    color: white;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ================= API =================

API_KEY = "0b5166d0e9f2ebf1486760302c1a3b20"

# ================= TITLE =================

st.markdown(
    '<div class="title">🌦 Weather Forecast Application</div>',
    unsafe_allow_html=True
)

# ================= INPUT BOX =================

city = st.text_input(
    "Enter City Name",
    placeholder="Example: Delhi, London, Tokyo"
)

# ================= BUTTON =================

if st.button("Search Weather"):

    if city != "":

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        data = requests.get(url).json()

        if data["cod"] != 200:

            st.error("❌ City Not Found")

        else:

            st.markdown(f"""

<div class="weather-box">

<h2 style="color:#38bdf8; text-align:center;">
Current Weather Report
</h2>

<div class="info-box">
    <div class="left-box">Weather Climate</div>
    <div class="right-box">{data["weather"][0]["main"]}</div>
</div>

<div class="info-box">
    <div class="left-box">Description</div>
    <div class="right-box">{data["weather"][0]["description"]}</div>
</div>

<div class="info-box">
    <div class="left-box">Temperature</div>
    <div class="right-box">{data["main"]["temp"]} °C</div>
</div>

<div class="info-box">
    <div class="left-box">Feels Like</div>
    <div class="right-box">{data["main"]["feels_like"]} °C</div>
</div>

<div class="info-box">
    <div class="left-box">Humidity</div>
    <div class="right-box">{data["main"]["humidity"]} %</div>
</div>

<div class="info-box">
    <div class="left-box">Pressure</div>
    <div class="right-box">{data["main"]["pressure"]} hPa</div>
</div>

<div class="info-box">
    <div class="left-box">Wind Speed</div>
    <div class="right-box">{data["wind"]["speed"]} m/s</div>
</div>

<div class="info-box">
    <div class="left-box">Country</div>
    <div class="right-box">{data["sys"]["country"]}</div>
</div>

</div>

""", unsafe_allow_html=True)

    else:
        st.warning("⚠ Please Enter City Name")