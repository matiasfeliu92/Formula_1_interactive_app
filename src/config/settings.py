from datetime import date, timedelta
import logging
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

class Settings:
    BASE_URL = "https://api.openf1.org/v1"
    SESSIONS_ENDPOINT = "/sessions"
    MEETINGS_ENDPOINT = "/meetings" ##/meetings?date_start>2025-02-01T00:00:00+00:00&date_start<2025-02-28T00:00:00+00:00&year=2025
    SESSIONS_ENDPOINT_WITH_DATE_RANGE = "/sessions?date_start>{}&date_end<{}"
    MEETINGS_ENDPOINT_WITH_DATE_RANGE = "/meetings?date_start>{}&date_start<{}"
    DRIVERS_ENDPOINT = "/drivers?meeting_key={}&session_key={}"
    CARS_ENDPOINT = "/car_data?driver_number={}&session_key={}&speed>=290"
    LAPS_ENDPOINT = "/laps?session_key={}&driver_number={}"
    MIN_DATE_RANGE = date(2023, 1, 1)
    MAX_DATE_RANGE = date.today() - timedelta(days=1)