
import requests
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Paris weather for past week
url = (
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude=48.85&longitude=2.35"
    f"&start_date={start_date}&end_date={end_date}"
    f"&daily=temperature_2m_max,temperature_2m_min"
    f"&timezone=Europe/Paris"
)

response = requests.get(url)
data = response.json()

print(data)
