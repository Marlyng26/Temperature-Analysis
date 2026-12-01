from pathlib import Path

from flask import Flask, jsonify
from sqlalchemy import create_engine, func, select
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import Session

app = Flask(__name__)
database = Path(__file__).resolve().parent / "Resources" / "hawaii.sqlite"
engine = create_engine(f"sqlite:///{database}")
Base = automap_base()
Base.prepare(autoload_with=engine)
Measurement = Base.classes.measurement
Station = Base.classes.station


@app.route("/")
def welcome():
    return "<br>".join([
        "Hawaii station records",
        '<a href="/api/v1.0/precipitation">Precipitation</a>',
        '<a href="/api/v1.0/stations">Stations</a>',
        '<a href="/api/v1.0/tobs">Temperature observations at the busiest station</a>',
        '<a href="/api/v1.0/2017-08-01">Temperatures from a start date</a>',
        '<a href="/api/v1.0/2017-08-01/2017-08-15">Temperatures within a date range</a>',
    ])


@app.route("/api/v1.0/precipitation")
def precipitation():
    with Session(engine) as session:
        rows = session.execute(select(Measurement.date, Measurement.prcp).order_by(Measurement.date))
        return jsonify([{"date": date, "prcp": prcp} for date, prcp in rows])


@app.route("/api/v1.0/stations")
def stations():
    with Session(engine) as session:
        return jsonify(list(session.scalars(select(Station.station).order_by(Station.station))))


@app.route("/api/v1.0/tobs")
def tobs():
    with Session(engine) as session:
        busiest = session.scalar(select(Measurement.station).group_by(Measurement.station)
                                 .order_by(func.count().desc(), Measurement.station).limit(1))
        cutoff = select(func.date(func.max(Measurement.date), "-1 year")).scalar_subquery()
        query = (select(Measurement.tobs)
                 .where(Measurement.station == busiest, Measurement.date >= cutoff)
                 .order_by(Measurement.date))
        return jsonify(list(session.scalars(query)))


@app.route("/api/v1.0/<start>")
@app.route("/api/v1.0/<start>/<end>")
def temperatures(start, end=None):
    query = select(func.min(Measurement.tobs), func.avg(Measurement.tobs),
                   func.max(Measurement.tobs)).where(Measurement.date >= start)
    if end is not None:
        query = query.where(Measurement.date <= end)
    with Session(engine) as session:
        low, average, high = session.execute(query).one()
        return jsonify(TMIN=low, TAVG=average, TMAX=high)


if __name__ == "__main__":
    app.run()
