# Smart Weather Alert App

## **Overview**

The **Smart Weather Alert App** is a Python Flask web application that fetches real-time weather information for any city using the **OpenWeatherMap API**.  
It demonstrates advanced API integration skills, including:  

- Async and structured API requests  
- Secure API key management with `.env`  
- Dynamic frontend updates with JavaScript fetch  
- Error handling for invalid or missing inputs  

---

## **Features**

- Search weather by city name.  
- Displays:  
  - City name  
  - Temperature (°C)  
  - Weather description  
  - Weather icon  
- Handles invalid cities or API errors gracefully.  
- Uses environment variables for secure API key storage.  

---

## **Project Structure**

```
weather-advanced/
├─ app.py                 # Flask backend
├─ .env                   # Environment variables (API key, PORT)
├─ templates/
│  └─ index.html          # Frontend HTML
├─ static/
│  ├─ style.css           # Stylesheet
│  └─ script.js           # Frontend JS for API calls
├─ requirements.txt       # Python dependencies
```

---

## **Installation**

1. Clone the repository:

```bash
git clone <your-repo-url>
cd weather-advanced
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

- **Windows:**  
```powershell
venv\Scripts\activate
```

- **Mac/Linux:**  
```bash
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## **Setup**

1. Create a `.env` file in the project root:

```env
API_KEY=your_openweathermap_api_key
PORT=5000
```

> Replace `your_openweathermap_api_key` with your actual OpenWeatherMap API key.

---

## **Run the App**

```bash
python app.py
```

- Open browser: `http://localhost:5000`  
- Enter a city name to see the real-time weather.

---

## **Technologies Used**

- Python 3.x  
- Flask  
- Requests & aiohttp (for API calls)  
- dotenv (for environment variables)  
- HTML, CSS, JavaScript  

---

## **Future Improvements**

- Add more weather details (wind speed, humidity, timezone).  
- Display 5-day forecast.  
- Add geolocation support for current location weather.  
- Integrate multiple APIs for richer data (e.g., air quality, sunrise/sunset times).  

---

## **License**

This project is open-source and free to use.