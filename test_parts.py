from parts.clouds import clouds
from parts.verdict import verdict

# A made-up night, so the tests don't need the internet
TONIGHT = {
    "date": "2027-01-06",
    "sunset": "16:27",
    "sunrise": "07:13",
    "hours": [
        {"time": "20:00", "clouds": 90, "temperature": 33.0},
        {"time": "21:00", "clouds": 10, "temperature": 30.5},
        {"time": "22:00", "clouds": 5, "temperature": 28.0},
    ],
}


def test_clouds_uses_9_pm():
    assert "10%" in clouds(TONIGHT)


def test_verdict_yes_when_one_hour_is_clear():
    assert verdict(TONIGHT) == "yes"


def test_verdict_no_when_every_hour_is_cloudy():
    cloudy_night = {"hours": [{"time": "20:00", "clouds": 90}, {"time": "21:00", "clouds": 50}]}
    assert verdict(cloudy_night) == "no"


def test_verdict_without_hours():
    assert verdict({}) == "got wrong data for tonight"
