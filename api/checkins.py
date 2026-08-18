from datetime import datetime, timedelta
import requests
import json


def get_checkins(user_id, headers):

    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)

    start = start_date.strftime("%Y-%m-%dT%H:%M:%S")
    end = end_date.strftime("%Y-%m-%dT%H:%M:%S")

    url = (
        f"https://thegymgroup.netpulse.com/np/exercisers/{user_id}/check-ins/history"
        f"?startDate={start}"
        f"&endDate={end}"
    )


    response = requests.get(
        url,
        headers=headers
    )

    print("Status:", response.status_code)

    

    return response.json()
