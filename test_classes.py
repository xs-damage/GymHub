from api.auth import login
from api.classes import get_classes


session = login()


club_uuid = session["club_uuid"]


classes = get_classes(
    session["headers"],
    club_uuid
)


for item in classes:

    workout = item["brief"]

    print(
        workout["name"],
        workout["instructor"]["fullName"],
        workout["reservable"]
    )
