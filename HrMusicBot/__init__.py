from HrMusicBot.core.bot import Ritik
from HrMusicBot.core.dir import dirr
from HrMusicBot.core.git import git
from HrMusicBot.core.userbot import Userbot
from HrMusicBot.misc import dbb, heroku

from .logging import LOGGER

dirr()
git()
dbb()
heroku()

app = Ritik()
userbot = Userbot()


from .platforms import *

Apple = AppleAPI()
Carbon = CarbonAPI()
SoundCloud = SoundAPI()
Spotify = SpotifyAPI()
Resso = RessoAPI()
Telegram = TeleAPI()
YouTube = YouTubeAPI()
