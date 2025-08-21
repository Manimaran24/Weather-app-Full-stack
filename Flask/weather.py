from flask import Flask, request, jsonify
from flask_restx import Resource, Namespace, Api
import requests
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
api = Api(app)

weather = Namespace('weather', path='/')
api.add_namespace(weather)

API_KEY = "696e9ad14065fa554adcb26120e4a9ce"  

@weather.route('/weather')
class WeatherAPI(Resource):
    def post(self):
        data = request.get_json()
        city = data.get('city') if data else None

        if not city:
            return jsonify({'error': 'City name is required'}), 400

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200 or 'error' in data:
            return jsonify({'error': 'City not found'}), 404

        result = {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'condition': data['weather'][0]['main'],
            'windspeed': data['wind']['speed']  
        }
        return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
