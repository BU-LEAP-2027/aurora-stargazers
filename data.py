import json
import urllib.request

URL = (
    "https://api.open-meteo.com/v1/forecast?latitude=42.35&longitude=-71.11"
    "&hourly=cloud_cover,temperature_2m&daily=sunset,sunrise"
    "&temperature_unit=fahrenheit&timezone=America/New_York&forecast_days=2"
)


# Downloads tonight's weather in Boston. It gives back something like this:
# {"date": "2027-01-06",
# "sunset": "16:27",
# "sunrise": "07:13",
#  "hours": [
#               {"time": "17:00", "clouds": 40, "temperature": 31.5},
#               ...until 05:00
#           ]
# }

# clouds: 0 is a clear sky, 100 is all clouds.
def get_tonight():
    with urllib.request.urlopen(URL) as response:
        weather = json.load(response)

    hours = []
    for i in range(17, 30):    # 17 is 5 pm today, 29 is 5 am tomorrow
        hours.append({
            "time": weather["hourly"]["time"][i][-5:],
            "clouds": weather["hourly"]["cloud_cover"][i],
            "temperature": weather["hourly"]["temperature_2m"][i],
        })
    return {
        "date": weather["daily"]["time"][0],
        "sunset": weather["daily"]["sunset"][0][-5:],
        "sunrise": weather["daily"]["sunrise"][1][-5:],
        "hours": hours,
    }
