import logging
import pandas as pd

from src.config.settings import Settings


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

class FilterSelector:
    def __init__(self, __st__):
        self.settings = Settings()
        self.st = __st__

    def create_filter_selector(self, __id_column__, __column_to_filter__, __df__:pd.DataFrame):
        logging.info(f"COLUMN ID ---> {__id_column__}, COLUMN TO FILTER ---> {__column_to_filter__}")
        df_with_options = __df__[[__column_to_filter__, __id_column__]].drop_duplicates().sort_values(__column_to_filter__)
        logging.info("DF WITH OPTIONS")
        logging.info(df_with_options)
        selected_options = self.st.multiselect(
            f"Select multiple options of {__column_to_filter__}",
            options=df_with_options[__column_to_filter__].unique().tolist()
        )
        logging.info(f"Selected labels: {selected_options}")
        return selected_options