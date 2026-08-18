from api.auth import login
from api.checkins import get_checkins
from database.save_checkins import save_checkins


def sync_checkins():

    session = login()

    visits = get_checkins(
        session["user_id"],
        session["headers"]
    )

    save_checkins(visits["checkIns"])

    return len(visits["checkIns"])
