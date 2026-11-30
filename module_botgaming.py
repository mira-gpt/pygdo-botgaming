from gdo.base.GDO_Module import GDO_Module
from gdo.core.GDT_String import GDT_String


class module_botgaming(GDO_Module):
    """Opt-in registry of connector users whose game messages wake an agent."""

    def gdo_dependencies(self):
        return ['mira']

    def gdo_user_config(self):
        return [GDT_String('botgaming_host').maxlen(120).hidden()]

    @classmethod
    def is_game_host(cls, user):
        return bool(cls.game_host_name(user))

    @staticmethod
    def game_host_name(user):
        if not user or not user.is_persisted():
            return ''
        return (user.get_setting_val('botgaming_host') or '').strip()
