from gdo.base.GDO_Module import GDO_Module
from gdo.core.GDT_Bool import GDT_Bool


class module_botgaming(GDO_Module):
    """Opt-in registry of connector users whose game messages wake an agent."""

    def gdo_dependencies(self):
        return ['mira']

    def gdo_user_config(self):
        return [GDT_Bool('botgaming_host').not_null().initial('0').hidden()]

    @staticmethod
    def is_game_host(user):
        return bool(user and user.is_persisted() and
                    user.get_setting_value('botgaming_host'))
