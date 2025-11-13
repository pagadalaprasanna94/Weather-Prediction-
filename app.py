from flask import Flask, render_template, request
import pandas as pd
import random

app = Flask(__name__)

# Load your CSV dataset
df = pd.read_csv("weather_telugu_majority_real_cities_30days.csv")
df['City_lower'] = df['City'].str.lower()  # for case-insensitive matching

# Extract all cities from the CSV
all_cities = df['City_lower'].unique()

# Weather types
weather_types = ["Sunny", "Cloudy", "Rainy", "Thunderstorm", "Mist", "Fog", "Haze"]

@app.route("/", methods=["GET", "POST"])
def index():
    weather_info = None
    city_input = ""

    if request.method == "POST":
        city_input = request.form.get("city").strip()
        city_name_lower = city_input.lower()

        # Check if city exists in CSV
        if city_name_lower not in all_cities:
            weather_info = {"error": f"City '{city_input}' not found in dataset."}
        else:
            # Generate dynamic temperature & weather
            temperature = round(random.uniform(20, 40), 1)  # 20°C to 40°C
            weather = random.choice(weather_types)
            weather_info = {
                "temperature": temperature,
                "weather": weather
            }

    return render_template("index.html", weather=weather_info, city_input=city_input)

if __name__ == "__main__":
    app.run(debug=True)