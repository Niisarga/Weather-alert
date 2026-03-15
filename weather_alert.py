import requests
import os 




sms_api_key=os.environ.get(MY_API_KEY)
sms_api_endpoint="https://www.fast2sms.com/dev/bulkV2"

# my_email="mail@yahoo.com"
# connection=smtp.SMTP("smtp.mail.yahoo.com",587)
# connection.starttls() # Secure the connection




api_key=os.environ.get(WEATHER_API_KEY)
api_endpoint="https://api.openweathermap.org/data/2.5/weather"

weather_parameters={
    # "q":"regina,ca",           
    "q":"new york,us",
    "appid":api_key,
    "cnt":3,
}

response = requests.get(api_endpoint, params=weather_parameters)
response.raise_for_status()  # to Check if the request was successful
weather_data=response.json()
print(weather_data)

print(weather_data["weather"][0]["id"])
will_rain="False"
for hourly_data in weather_data["weather"]:
    condition_code=hourly_data["id"]
    if condition_code>700:
        print("no rain")
    elif int(condition_code)<700:
        will_rain="True"
        
        if will_rain=="True":
            print("Bring an umbrella")

if will_rain:
    message = f"☔ Hi Babbi, you have a great day today!\n Rain Alert! Bring an umbrella today in {"q"}!"
    payload = {
        "message": message,
        "language": "english",
        "numbers": [8088002141,8884326069]
    }
    headers = {
        "authorization": sms_api_key,
        "Content-Type": "application/json"
    }

    sms_response = requests.post(sms_api_endpoint, json=payload, headers=headers)
    print(sms_response.json())
else:
    print("No rain today 🌞")

print(api_key)