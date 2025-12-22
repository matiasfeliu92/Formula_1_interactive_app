import logging
import streamlit as st
import pandas as pd

from src.components.filter_selector import FilterSelector
from src.components.range_date_selector import RangeDate
from src.config.settings import Settings
from src.scripts.extract import Extract

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

class Main:
    start_date = None
    end_date = None

    def __init__(self):
        self.range_date_selector = RangeDate(st)
        self.filter_selector = FilterSelector(st)
        self.settings = Settings()
        self.extract = Extract()
        self.meetings = None
        self.sessions = None
        self.drivers = pd.DataFrame()
        self.laps = None
    
    def run(self):
        st.title('Interactive Formula 1 app')
        with st.sidebar:
            self.start_date, self.end_date = self.range_date_selector.create_date_range()
            logging.info(f"---------------MIN DATE: {self.start_date} ---> MAX DATE: {self.end_date}---------------")
            sessions_endpoint = self.settings.SESSIONS_ENDPOINT if not self.start_date and not self.end_date else self.settings.SESSIONS_ENDPOINT_WITH_DATE_RANGE.format(self.start_date, self.end_date)
            meetings_endpoint = self.settings.MEETINGS_ENDPOINT if not self.start_date else self.settings.MEETINGS_ENDPOINT_WITH_DATE_RANGE.format(self.start_date, self.end_date)
            st.session_state.sessions = self.extract.extract_data(sessions_endpoint)
            st.session_state.meetings = self.extract.extract_data(meetings_endpoint)
            st.session_state.filtered_drivers = pd.DataFrame()
            st.session_state.laps = pd.DataFrame()
            meetings = st.session_state.meetings
            logging.info(f"EL DATAFRAME MEETINGS TIENE {meetings.shape[0]}")
            logging.info(meetings.info())
            sessions = st.session_state.sessions
            logging.info(f"EL DATAFRAME SESSIONS TIENE {sessions.shape[0]}")
            logging.info(sessions.info())

            ## FILTRAMOS LAS MEETINGS POR meeting_official_name SELECCIONADAS
            options_filtered_meetings_by_official_name = self.filter_selector.create_filter_selector("meeting_key", "meeting_official_name", meetings)
            filtered_meetings_by_official_name = meetings[(meetings["meeting_official_name"].isin(options_filtered_meetings_by_official_name))]
            st.session_state.filtered_meetings = filtered_meetings_by_official_name
            logging.info("FILTERED MEETINGS BY NAME")
            logging.info(filtered_meetings_by_official_name.info())
            logging.info(filtered_meetings_by_official_name)

            ## FILTRAMOS LAS SESSIONS POR meeting_key
            sessions_filtered_by_meeting_name = sessions[(sessions["meeting_key"].isin(filtered_meetings_by_official_name.meeting_key.unique().tolist()))]

            ## FILTRAMOS LAS SESSIONS POR session_name
            options_filtered_sessions_by_name = self.filter_selector.create_filter_selector("session_key", "session_name", sessions_filtered_by_meeting_name)
            logging.info("OPTIONS FILTERED SESSIONS BY NAME")
            logging.info(options_filtered_sessions_by_name)
            sessions_filtered_by_session_name = sessions_filtered_by_meeting_name[(sessions_filtered_by_meeting_name["session_name"].isin(options_filtered_sessions_by_name))]
            st.session_state.filtered_sessions = sessions_filtered_by_session_name
            logging.info("FILTERED SESSIONS BY SESSION NAME")
            logging.info(sessions_filtered_by_session_name.info())
            logging.info(sessions_filtered_by_session_name)

            ## EXTRAEMOS LOS DRIVERS
            for _, row in sessions_filtered_by_session_name.iterrows():
                meeting_key = row["meeting_key"]
                session_key = row["session_key"]
                endpoint = self.settings.BASE_URL+self.settings.DRIVERS_ENDPOINT.format(meeting_key, session_key)
                logging.info(f"QUERY A -----> {endpoint}")
                df_drivers = self.extract.extract_data(endpoint)
                self.drivers = pd.concat([self.drivers, df_drivers], ignore_index=True)
            logging.info("DRIVERS BY MEETINGS AND SESSIONS")
            logging.info(self.drivers.info())
            logging.info(self.drivers)

            if not self.drivers.empty:
                options_filtered_drivers = self.filter_selector.create_filter_selector("driver_number", "full_name", self.drivers)
                filtered_drivers = self.drivers[self.drivers.full_name.isin(options_filtered_drivers)]
                st.session_state.filtered_drivers = filtered_drivers
                logging.info("FILTERED DRIVERS")
                logging.info(filtered_drivers.info())
                logging.info(filtered_drivers)
                
                df_laps = self.extract.extract_data(self.settings.BASE_URL+self.settings.LAPS_ENDPOINT, filtered_drivers)
                st.session_state.laps = df_laps
                logging.info("LAPS BY DRIVERS AND SESSIONS")
                logging.info(df_laps.info())
                logging.info(df_laps)
            
                sessions_and_meetings = st.session_state.filtered_meetings.merge(st.session_state.filtered_sessions, how="inner", on="meeting_key")
                logging.info("UNIFIED MEETINGS AND SESSIONS")
                logging.info(sessions_and_meetings.info())
                cols_to_drop = [
                    "circuit_key_x",
                    "circuit_short_name_x",
                    "location_x",
                    "country_key_x",
                    "country_code_x",
                    "country_name_x",
                    "gmt_offset_x",
                    "date_start_x",
                    "year_x",
                ]
                sessions_and_meetings = sessions_and_meetings.drop(
                    columns=cols_to_drop,
                    errors="ignore"
                )
                for col_ in sessions_and_meetings.columns:
                    if "_y" in col_:
                        sessions_and_meetings.rename(columns={col_: col_.replace("_y", "")}, inplace=True)
                logging.info("UNIFIED MEETINGS AND SESSIONS WITHOUT DUPLICATED COLUMNS")
                logging.info(sessions_and_meetings.info())

                sessions_meetings_and_drivers = sessions_and_meetings.merge(st.session_state.filtered_drivers, how="inner", on=["session_key", "meeting_key"])
                logging.info("UNIFIED SESSIONS, MEETINGS AND DRIVERS")
                logging.info(sessions_meetings_and_drivers.info())

                laps_by_sessions_meetings_and_drivers = sessions_meetings_and_drivers.merge(st.session_state.laps, how="inner", on=["session_key", "meeting_key", "driver_number"])

                cols_to_drop = [
                    "date_start_x"
                ]

                laps_by_sessions_meetings_and_drivers = laps_by_sessions_meetings_and_drivers.drop(columns=cols_to_drop)

                laps_by_sessions_meetings_and_drivers = laps_by_sessions_meetings_and_drivers.rename(columns={
                    "country_code_x": "event_country_code",
                    "country_code_y": "driver_country_code",
                    "date_start_y": "lap_date_start"
                })
                st.session_state.laps = laps_by_sessions_meetings_and_drivers
                logging.info("UNIFIED LAPS BY MEETINGS DRIVERS AND SESSIONS")
                logging.info(laps_by_sessions_meetings_and_drivers.info())

        with st.spinner("Loading data... please wait"):
            if not st.session_state.laps.empty:
                st.dataframe(st.session_state.laps.sample(10))

main = Main()
main.run()