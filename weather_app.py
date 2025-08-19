import streamlit as st
import requests

API_KEY = '7e59289d99b8b08676e6fa635051730b'

st.title("Weather App")
city = st.text_input("Enter city name:")

if city:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        city_name = data['name']
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']

        st.success(f"Weather in {city_name}:")
        st.write(f"**Temperature:** {temperature}°C")
        st.write(f"**Humidity:** {humidity}%")
        st.write(f"**Condition:** {description.title()}")
    else:
        st.error("City not found or API error. Please check the spelling or try another city.")
