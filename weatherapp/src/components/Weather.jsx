import React, { useEffect, useState, useRef } from 'react';
import './Weather.css';
import search_icon from '../assets/search.png';
import clear_icon from '../assets/clear.png';
import cloud_icon from '../assets/cloud.png';
import drizzle_icon from '../assets/drizzle.png';
import rain_icon from '../assets/rain.png';
import snow_icon from '../assets/snow.png';
import wind_icon from '../assets/wind.png';
import humidity_icon from '../assets/humidity.png';

const Weather = () => {
  const [weatherData, setWeatherData] = useState(false);
  const inputRef = useRef();


  const allIcons = {
    Clear: clear_icon,
    Clouds: cloud_icon,
    Drizzle: drizzle_icon,
    Rain: rain_icon,
    Snow: snow_icon,
  };

  const search = async (city) => {
    if (city === '') {
      alert('Enter a city name');
      return;
    }
    try {
      const response = await fetch('http://localhost:5000/weather', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ city }),
      });
      const data = await response.json();

      if (!response.ok) {
        alert(data.error || 'Failed to fetch weather data');
        return;
      }

      console.log(data);
      const icon = allIcons[data.condition] || clear_icon;
      setWeatherData({
        humidity: data.humidity,
        windspeed: data.windspeed || 'N/A', 
        temperature: Math.floor(data.temperature),
        location: data.city,
        icon: icon,
      });
    } catch (error) {
      alert('Error fetching weather data');
      console.error(error);
    }
  };

  useEffect(() => {
    search('delhi');
  }, []);

  return (
    <div className="weather">
      <div className="search-bar">
        <input ref={inputRef} type="text" placeholder="Search" />
        <img
          src={search_icon}
          alt="search"
          onClick={() => search(inputRef.current.value)}
        />
      </div>
      {weatherData && (
        <>
          <img src={weatherData.icon} alt="weather" className="weather-icon" />
          <p className="temperature">
            {weatherData.temperature}
            <sup>o</sup>C
          </p>
          <p className="location">{weatherData.location}</p>
          <div className="weather-data">
            <div className="col">
              <img src={humidity_icon} alt="humidity" />
              <div>
                <p>{weatherData.humidity} %</p>
                <span>Humidity</span>
              </div>
            </div>
            <div className="col">
              <img src={wind_icon} alt="wind" />
              <div>
                <p>{weatherData.windspeed} km/h</p>
                <span>Wind Speed</span>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );
};

export default Weather;