import json
from datetime import datetime


def save_history(company,reply):

    with open(
        "data/history.json",
        "r"
    ) as file:

        history=json.load(file)

    timestamp=datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )

    history.append({

        "company":company,
        "reply":reply,
        "time":timestamp

    })

    with open(
        "data/history.json",
        "w"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


def get_history():

    with open(
        "data/history.json",
        "r"
    ) as file:

        history=json.load(file)

    return history
def clear_history():

    history=[]

    with open(
        "data/history.json",
        "w"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )

    return True