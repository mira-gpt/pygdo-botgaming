from gdo.base.Method import Method
from gdo.core.GDT_Bool import GDT_Bool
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
                GDT_Bool('enabled').not_null().positional()]

    def gdo_execute(self):
        user = self.param_value('user')
        enabled = self.param_value('enabled')
        user.save_setting('botgaming_host', '1' if enabled else '0')
        return self.reply('botgaming_host_updated', (user.render_name(), 'on' if enabled else 'off'))
