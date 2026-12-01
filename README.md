# Rainfall and temperature at Hawaii weather stations

The records span January 1, 2010 through August 23, 2017. There are nine stations, and station `USC00519281` has the most observations (2,772). I used that station for a closer look at temperatures in the final year of the dataset.

[Climate notebook](climate_starter.ipynb) · [Precipitation chart](Images/precipitation.png) · [Station temperature histogram](Images/station-histogram.png)

## Try the local API

Install Flask and SQLAlchemy, then run `python app.py` from the repository root. Open `http://127.0.0.1:5000/` for the route list. The app uses the [SQLite database in Resources](Resources/hawaii.sqlite).

| Route | Returns |
| --- | --- |
| `/api/v1.0/precipitation` | Recorded dates and precipitation values |
| `/api/v1.0/stations` | Station identifiers |
| `/api/v1.0/tobs` | Daily temperature observations from the busiest station in the final year |
| `/api/v1.0/2017-08-01/2017-08-15` | Minimum, average, and maximum temperatures across stations for the inclusive date range |

Omit the end date to summarize observations from the start date through the end of the archive.
