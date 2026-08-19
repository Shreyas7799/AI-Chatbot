from groq import Groq
import streamlit as st
import requests

client = Groq(
    api_key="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"
)

# -----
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
    # data = requests.get(url).json()
    data = response.json()
    
    temp = data["current_weather"]["temperature"]
    wind = data["current_weather"]["windspeed"]
    
    # return f"{data['current_weather']['temp']}"
    return f"The current temperature in {city.title()} is {temp}°C with a wind speed of {wind} km/h."
# ---------


st.title("DCL CHATBOT")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_prompt = st.text_area(
    "Enter your prompt here!!",
    placeholder = "Ask me anything!!"
)

if st.button("Generate the response"):
    
    if user_prompt:
        
        #store the user prompt
        st.session_state.messages.append(
            {
                "role":"user",
                "content":user_prompt
            }
        )
        
        # response = client.chat.completions.create(
        #     model = "llama-3.3-70b-versatile",
        #     messages = st.session_state.messages
        # )
        
        # ======
        # Check if the user is asking about weather
        if "weather" in user_prompt.lower():

            weather = getWeather("bangalore")   # Hardcoded for now

            prompt = f"""
        User Question:
        {user_prompt}

        Weather Data:
        {weather}

        Answer the user's question using the weather data.
        """

            messages = [{"role": "user", "content": prompt}]

        else:
            messages = st.session_state.messages

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        # ============
        
        answer = response.choices[0].message.content

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

    else:
        st.warning("Please enter the prompt")
        
st.subheader("Conversation history")

for message in st.session_state.messages:
    
    if message["role"] == "user":
        st.write(f" User:{message['content']}")
        
    elif message["role"] == "assistant":
        st.write(f" AI:{message['content']}")