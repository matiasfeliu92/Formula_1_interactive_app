import logging
from src.config.settings import Settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

class RangeDate:
    def __init__(self, __st__):
        self.settings = Settings()
        self.start_date = None
        self.end_date = None
        self.st = __st__

    def create_date_range(self):
        dates = self.st.date_input(
            "Seleccioná un rango de fechas",
            value=(self.settings.MIN_DATE_RANGE, self.settings.MAX_DATE_RANGE),
            min_value=self.settings.MIN_DATE_RANGE,
            max_value=self.settings.MAX_DATE_RANGE
        )
        if isinstance(dates, tuple) and len(dates) == 2:
            self.start_date, self.end_date = dates
        else:
            self.st.info("Seleccioná una fecha de inicio y una de fin")
        self.st.write(f"Rango de fechas entre {self.start_date} y {self.end_date}")
        return self.start_date, self.end_date