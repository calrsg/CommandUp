import requests

from utils.conf import Conf

class OsuApi:
    def __init__(self):
        self.CONF = Conf()
        self.api_url = "https://osu.ppy.sh/api/"

    async def get_player(self, username) -> dict | int:
        request = requests.get(f"{self.api_url}get_user?k={self.CONF.osu_api_key}&u={username}&m=0&type=id")
        if request.status_code != 200:
            return 0
        data = request.json()
        if data is None or len(data) == 0:
            return -1
        return data[0]