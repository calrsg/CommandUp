import json

class Conf:

    instance = None

    def __new__(cls):
        if cls.instance is None:
            cls.instance = super(Conf, cls).__new__(cls)
        return cls.instance

    def __init__(self):
        # Discord Bot Token, uses bot_token unless dev_bot_token is filled and dev flag is true
        self.__DISCORD_BOT_TOKEN = ""
        # A list of command prefixes that may be used for non slash commands
        self.__DISCORD_COMMAND_PREFIXES = ""
        # The ID of a google sheet, the string after /d/ and before /edit in the URL
        self.__SHEET_ID = ""
        # The range in the sheet to fill the discord/osu ID, e.g. Sheet1!A1:B512
        self.__SHEET_RANGE = ""
        # osu! API key
        self.__OSU_API_KEY = ""
        # The name of the tournament, used in command descriptions and messages
        self.__TOURNAMENT_NAME = ""
        # The ID of the Discord Role given to players after signing up
        self.__PLAYER_ROLE_ID = 0
        # The server where the above role can be found (This bot must be in the server and have permissions to manage roles)
        self.__SERVER_ID = 0
        self.load_config()

    def load_config(self):
        try:
            with open("config.json") as file:
                contents = json.loads(file.read())

                # discord conf
                dev = contents['discord']['dev']
                self.__DISCORD_BOT_TOKEN = contents['discord']['dev_bot_token'] if dev else contents['discord']['bot_token']
                self.__DISCORD_COMMAND_PREFIXES = contents['discord']['command_prefixes']

                # sheet conf
                self.__SHEET_RANGE = contents["sheet"]["sheet_range"]
                self.__SHEET_ID = contents["sheet"]["sheet_id"]
                self.__SHEET_LINK = contents["sheet"]["sheet_link"]

                # osu conf
                self.__OSU_API_KEY = contents["osu"]["api_key"]

                # tournament conf
                self.__TOURNAMENT_NAME = contents['tournament']['name']
                self.__PLAYER_ROLE_ID = contents['tournament']['player_role_id']
                self.__SERVER_ID = contents['tournament']['server_id']
                
                file.close()
                print("config loaded successfully.")

        except FileNotFoundError as e:
            with open("config.json", "w") as f:
                json.dump({
                    "discord": {
                        "bot_token": "",
                        "dev_bot_token": "",
                        "command_prefixes": [],
                        "dev": False
                    },
                    "sheet": {
                        "sheet_range": "",
                        "sheet_id": "",
                        "sheet_link": ""
                    },
                    "osu": {
                        "api_key": ""
                    },
                    "tournament": {
                        "name": "",
                        "player_role_id": 0,
                        "server_id": 0
                    }
                }, f, indent=2)
                print("Default config has been generated, please fill in all fields excluding dev_bot_token.")
                exit()
        except Exception as e:
            print(f"An error occurred while loading the config: {e}")
        
    @property
    def discord_bot_token(self) -> str:
        return self.__DISCORD_BOT_TOKEN

    @property
    def discord_command_prefixes(self) -> str:
        return self.__DISCORD_COMMAND_PREFIXES
    
    @property
    def sheet_range(self) -> str:
        return self.__SHEET_RANGE

    @property
    def sheet_id(self) -> str:
        return self.__SHEET_ID
    
    @property
    def sheet_link(self) -> str:
        return self.__SHEET_LINK
    
    @property
    def osu_api_key(self) -> str:
        return self.__OSU_API_KEY

    @property
    def tournament_name(self) -> str:
        return self.__TOURNAMENT_NAME

    @property
    def player_role_id(self) -> int:
        return self.__PLAYER_ROLE_ID
    
    @property
    def server_id(self) -> int:
        return self.__SERVER_ID