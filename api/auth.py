import requests
import os
from dotenv import load_dotenv
load_dotenv()

def login():

    base_headers = {
        "accept": "application/json",
        "accept-encoding": "gzip",
        "connection": "Keep-Alive",
        "host": "thegymgroup.netpulse.com",
        "user-agent": "okhttp/3.12.3",
        "x-np-api-version": "1.5",
        "x-np-app-version": "7.7",
        "x-np-user-agent": "clientType=MOBILE_DEVICE; devicePlatform=ANDROID; deviceUid=; applicationName=The Gym Group; applicationVersion=5.0; applicationVersionCode=38"
    }


    profile_headers = base_headers.copy()

    base_headers["content-type"] = "application/x-www-form-urlencoded"
    
    username = os.getenv("GYM_USERNAME")
    password = os.getenv("GYM_PASSWORD")
    
    if not username or not password:
        raise RuntimeError(
                            "Missing GYM_USERNAME or GYM_PASSWORD enviroment variables.")

    creds = {
        "username": username,
        "password": password
    }



    response = requests.post(
        "https://thegymgroup.netpulse.com/np/exerciser/login",
        data=creds,
        headers=base_headers
    )


    if response.status_code != 200:
        raise Exception(response.text)


    cookie = response.headers.get("Set-Cookie")


    if not cookie:
        raise Exception("No login cookie returned")


    profile_headers["cookie"] = cookie


    data = response.json()


    return {
        "user_id": data["uuid"],
        "club_uuid": data["homeClubUuid"],
        "company_uuid": data["chainUuid"],
        "headers": profile_headers
    }
