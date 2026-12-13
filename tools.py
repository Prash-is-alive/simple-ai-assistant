from datetime import datetime
import requests

def get_current_time():
    return datetime.now()

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    return response.text

def get_city():
    return "Mumbai"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Tells the current time using the python3 datetime function",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Returns the live weather of a given city. The city must be a real city name (e.g. 'Mumbai'), never a phrase like 'my location'. If the user refers to their own/current/home location, call get_city first and use its result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "A real city name only, e.g. 'Mumbai'. Not a phrase like 'my current location'."
                    }
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_city",
            "description": "This function returns the city of the user. Call this first whenever the user refers to their own/current/home city or location, then pass the result to other tools that need a city.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time":get_current_time,
    "get_city_weather":get_city_weather,
    "get_city":get_city,
}