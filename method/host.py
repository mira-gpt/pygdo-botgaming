from gdo.base.Method import Method
from gdo.core.GDT_RestOfText import GDT_RestOfText
from gdo.core.GDT_User import GDT_User


class host(Method):
    """Enable or disable immediate game-message routing for a connector user."""

    def gdo_user_permission(self):
        return 'admin'

    @classmethod
    def gdo_trigger(cls) -> str:
        return "game.host"

    def gdo_parameters(self):
        return [GDT_User('user').not_null().positional(),
                GDT_RestOfText('game')]

    def gdo_execute(self):
        user = self.param_value('user')
        game = ' '.join((self.param_val('game') or '').split())
        if game.casefold() in ('off', '0'):
            game = ''
        if len(game) > 120 or any(ord(char) < 32 or 127 <= ord(char) <= 159 for char in game):
            return self.err('botgaming_invalid_game')
        user.save_setting('botgaming_host', game)
        return self.reply('botgaming_host_updated', (user.render_name(), game or 'off'))
