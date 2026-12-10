from datetime import datetime

def get_current_time():
    return datetime.now()

TOOLS = [
    {
    "type":"function",
    "function" : {
        "name":"get_current_time",
        "description":"Tells the current time using the python3 datetime function",
        "parameters" : {
            "type":"object",
            "properties":{},
        },
    }
    },
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time":get_current_time,
}