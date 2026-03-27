import api

def get_weather(city_entry, result_label):
    city = city_entry.get().strip()
    # Call the logic from the other file
    data = api.fetch_weather_data(city)

    if data["status_code"] == 200:
        report = f"City: {data['city']}\nTemp: {data['temp']}°C\nSky: {data['description']}"
        result_label.config(text=report, fg="black")
    else:
        result_label.config(text=data["message"], fg="red")