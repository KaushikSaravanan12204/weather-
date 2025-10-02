from flask import Flask, render_template, request
from geopy.geocoders import Nominatim
import requests
app= Flask(__name__)
API_KEY='910cb8499c673b1c84e01e171dbe3c90'

@app.route('/', methods=['GET', 'POST'])
def weather():
    data=None
    if request.method == 'POST':
        zipcode = request.form['zipcode']
        country = request.form['country']
        geolocator = Nominatim(user_agent="weather_app")
        location = geolocator.geocode(f"{zipcode}, {country}")
        
        if location:
            lat, lon = location.latitude, location.longitude
            url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={API_KEY}&units=imperial"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
            else:
                data={'error':'Weather API failed to return data.'}
        else:
            data={'error': 'Could not find location for the zip and country.'}
    return render_template('weather.html', weather=data)
if __name__=='__main__':
    app.run(debug=True)

