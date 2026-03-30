import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('ELECTRICITY_MAPS_API_TOKEN')
ZONE = os.getenv('MY_ZONE')

def get_carbon_intensity():
    url = f"https://api.electricitymaps.com/v3/carbon-intensity/latest?zone={ZONE}"
    headers = {"auth-token": TOKEN}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()['carbonIntensity']
        return 720 # Sandbox Fallback
    except:
        return 720
