# Can I see the stars in Boston tonight?

You want to go outside and look at the stars, but clouds, a bright Moon or a late sunset can ruin it. In its current state, this project can only tell how cloudy it is going to be at 9 pm in Boston. But this is of course boring! Instead, we want to be able to choose the time and the location, and see whether there is any real chance to see any stars.

**Where the weather comes from:** [Open-Meteo](https://open-meteo.com), free and without a key.

**Run it:** right-click `make_page.py`, choose **Run**, then open `page.html` in your browser. How cloudy will it be tonight?

**Start with [GUIDE.md](GUIDE.md):** it shows you how to set up your team, and how to finish a card.

## Where your data comes from

**What is an API?** It's how one program asks another program for something. Your page asks Open-Meteo: "What will the weather be in Boston tonight?"

**The answer is a JSON:** text that looks a lot like a Python dictionary, with keys and values. `json.load` in `data.py` turns it into a real dictionary, so you can use it just like the ones from Day 1.

Here are some keys within that JSON that might be useful for you for now:

```json
{
  "hourly": {
    "time": ["2027-01-06T17:00", "2027-01-06T18:00"],
    "cloud_cover": [40, 35],
    "temperature_2m": [31.5, 30.2]
  },
  "daily": {
    "sunset": ["2027-01-06T16:27"]
  }
}
```

The lists belong together: the first time goes with the first cloud cover and the first temperature. So at 17:00, 40% of the sky is clouds.

`data.py` already picks out what you need for tonight. In your functions, you get this smaller dictionary, called `tonight`:

```python
{
    "date": "2027-01-06",
    "sunset": "16:27",
    "sunrise": "07:13",
    "hours": [
        {"time": "17:00", "clouds": 40, "temperature": 31.5},
        {"time": "18:00", "clouds": 35, "temperature": 30.2},
    ],
}
```

The JSON above is a short version. It usually comes with more info, so feel free to explore it yourself: [open the real JSON](https://api.open-meteo.com/v1/forecast?latitude=42.35&longitude=-71.11&hourly=cloud_cover,temperature_2m&daily=sunset,sunrise&temperature_unit=fahrenheit&timezone=America/New_York&forecast_days=2). If it's hard to read, tick **Pretty-print** at the top (in Chrome). You can read more on it in [the documentation](https://open-meteo.com/en/docs), or ask your AI to explain it to you:

> I know Python lists and dictionaries, but JSON is new to me. Explain what each key in this JSON means, and show me how to get one value out of it. Don't write my project for me. Here is the JSON: (paste it here)

## Must-do cards

Start with these! Each card is a task for your Kanban board: one pair works on one file. The files in `parts/` are already connected to the page, so as soon as your function returns some text, you will see it.

| Card | File | Done when |
|---|---|---|
| **Level 1.** Yes or no? | `parts/verdict.py` | The page gives one clear answer on whether stars are visible tonight |
| **Level 1.** When does it get dark? | `parts/sunset.py` | It shows the sunset and when it's really dark (nautical night) |
| **Level 2.** Make it look good | `style.css` | It's easy to read on a phone and it looks the way you want it to look |
| **Level 2.** What should I wear? | `parts/cold.py` | The advice changes with the temperature |
| **Level 3.** How bright is the Moon? | `parts/moon.py` | It says so in words and you have a a test that checks correctness for one date you looked up |
| **Level 3.** The whole night | `parts/whole_night.py` | A table shows every hour, and the best hour stands out |
| **Level 3.** Test a teammate's part | `test_parts.py` | Every finished part has a test, and all of them pass |

## Wow cards

Done with the must-do cards? Pick any of these in any order! For a new part, make a new file in `parts/`. Don't forget to import it and add it in `page.py`, or it won't show up.

| Card | How to start | Done when |
|---|---|---|
| The sky above you | Put this in an `<iframe>`: `https://virtualsky.lco.global/embed/index.html?longitude=-71.11&latitude=42.35&projection=stereo` | The page shows tonight's stars with their names |
| Draw your own star map | After the first sky card: ask AI how to turn a star's position into a place on the screen | The brightest 20 stars are in the right place |
| The best hour | Find the hour with the fewest clouds | The page says: go outside at 23:00 |
| Other cities | Read `visitor.get("city")`. `data.py` needs the city's latitude and longitude | Adding `?city=Tokyo` to the address changes the answer |
| Draw the Moon | Ask AI for an SVG picture of a Moon | The shape matches tonight's Moon |
| The next 7 nights | Change `forecast_days` in `data.py` | It names the best night of the week |
| Shooting stars | Look up this year's meteor showers and write a `meteors.csv` | It counts the days until the next one |
