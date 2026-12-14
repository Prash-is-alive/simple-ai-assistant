import requests, json
from datetime import datetime
from Utilities.utilities import log

def get_current_time():
    return datetime.now()

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    response.raise_for_status() # this will raise HTTPError if something goes wrong
    return response.text

def get_city():
    return "Mumbai"

def make_request(url, method):
    if method == 'GET':
        response = requests.get(url)
    elif method == 'POST':
        response = requests.post(url)
    else:
        return "Unsupported method"
    
    return response.json()

def run_tool(tool_call):
    try:
        function = FUNCTION_NAME_TO_FUNCTION_MAP[tool_call.function.name]
        function_arguments = json.loads(tool_call.function.arguments or "{}")
        log(f"{tool_call.function.name}({function_arguments})")
        result = function(**function_arguments)
    except Exception as e:
        result = f"Error running the function: {tool_call.function.name}: {e}"
    
    log(f" -> result: {result}")
    return str(result)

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
            "name": "make_request",
            "description": "This method will take the url you want to fetch the results for and the method (GET or POST). use this whenever you want to get the any information or latest information from the web",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "This the url you want to hit for getting the results from the web."
                    },
                      "method": {
                        "type": "string",
                        "enum":["GET","POST"],
                        "description": "The method type using which you want to make the requests. it can be either GET or POST depending on what type of request you are trying to make"
                    },
                },
                "required": ["url", "method"],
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
    "make_request":make_request
}