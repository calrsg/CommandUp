from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from utils.conf import Conf

class Sheet:

    def __init__(self):
        self.CONF = Conf()
        self.SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
        self.SERVICE_ACCOUNT_FILE = 'credentials.json'
        self.sheet = self.build()

    def build(self):
        creds = service_account.Credentials.from_service_account_file(
            self.SERVICE_ACCOUNT_FILE, scopes=self.SCOPES)
        try:
            service = build("sheets", "v4", credentials=creds)
            sheet = service.spreadsheets()
        except HttpError as err:
            print(f"API Error: {err}")
        return sheet

    def read(self):
        result = self.sheet.values().get(
            spreadsheetId=self.CONF.sheet_id, 
            range=self.CONF.sheet_range
        ).execute()
        
        values = result.get("values", [])
        # list to dict magic
        return {row[0]: row[1] for row in values if len(row) >= 2}

    def update(self, values: dict):
            values = [[osu_id, discord_id] for osu_id, discord_id in values.items()]
            
            body = {
                'values': values
            }
            self.sheet.values().clear(
                spreadsheetId=self.CONF.sheet_id, 
                range=self.CONF.sheet_range
            ).execute()
            
            self.sheet.values().update(
                spreadsheetId=self.CONF.sheet_id,
                range=self.CONF.sheet_range,
                valueInputOption="USER_ENTERED",
                body=body
            ).execute()