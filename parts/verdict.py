# Card: yes or no?
# Decide it as a team: how many clouds are too many? The loop in clouds.py finds 9 pm

# tonight is a dictionary with tonight's weather: look at the example at the top of data.py
# should return a string with a one word verdict
def verdict(tonight):
    hasOneGoodHour = False
    if "hours" not in tonight or tonight["hours"] == "":
        return "got wrong data for tonight"

    for weather_at_hour in tonight["hours"]:
        if weather_at_hour["clouds"] < 50:
            hasOneGoodHour = True

    return "yes" if hasOneGoodHour else "no"