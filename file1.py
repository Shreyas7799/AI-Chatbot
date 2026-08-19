import streamlit as st
import requests
from groq import Groq

def getWeather(city):
    cities = {
        "bangalore":(12.79,77.99),
        "mumbai":(19.0,72.3)
    }
    
    if city.lower() not in cities:
        return "City not found or defined"
    
    lat, longi = cities[city.lower()]
    # url = (f"https://open-meteo.com/en/docs?latitude={lat}&longitude={longi}")
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={longi}&current_weather=true"
    )
    
    response = requests.get(url)
    data = requests.get(url).json()
    
    temp = data["current_weather"]["temperature"]
    wind = response["current_weather"]["windspeed"]
    
    # return f"{data['current_weather']['temp']}"
    return f"The current temperature in {city.title()} is {temp}°C with a wind speed of {wind} km/h."

print(getWeather("bangalore"))