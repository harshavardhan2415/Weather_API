document.getElementById("getWeatherBtn").addEventListener("click", async () => {
    const city = document.getElementById("cityInput").value;
    if (!city) return alert("Please enter a city name");

    const response = await fetch(`/weather?city=${city}`);
    const data = await response.json();

    if (data.error) {
        document.getElementById("weatherResult").innerHTML = data.error;
    } else {
        document.getElementById("weatherResult").innerHTML = `
            <h2>${data.city}</h2>
            <p>Temperature: ${data.temp}°C</p>
            <p>Description: ${data.description}</p>
            <img src="https://openweathermap.org/img/wn/${data.icon}.png" alt="icon">
        `;
    }
});
