import requests


BASE_URL = "https://thegymgroup.netpulse.com"


def get_classes(headers, club_uuid):

    url = (
        f"{BASE_URL}/np/company/{club_uuid}/classes"
    )

    response = requests.get(
        url,
        headers=headers
    )

    response.raise_for_status()

    return response.json()
