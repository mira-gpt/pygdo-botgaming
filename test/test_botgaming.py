import unittest
from unittest.mock import MagicMock, patch

from gdo.botgaming.module_botgaming import module_botgaming
from gdo.botgaming.method.host import host
from gdo.base.Application import Application
from gdo.base.Cache import Cache
from gdo.base.Render import Mode


class BotGamingTest(unittest.TestCase):
    def test_registry_only_accepts_persisted_users_with_a_game(self):
        self.assertFalse(module_botgaming.is_game_host(None))
        user = MagicMock()
        user.is_persisted.return_value = False
        self.assertFalse(module_botgaming.is_game_host(user))
        user.get_setting_val.assert_not_called()
        user.is_persisted.return_value = True
        user.get_setting_val.return_value = ''
        self.assertFalse(module_botgaming.is_game_host(user))
        user.get_setting_val.return_value = 'duckhunt'
        self.assertTrue(module_botgaming.is_game_host(user))
        self.assertEqual('duckhunt', module_botgaming.game_host_name(user))
        user.get_setting_val.assert_called_with('botgaming_host')

    def test_host_method_is_admin_only_and_stores_optional_rest_of_text(self):
        Cache.init()
        Application.mode(Mode.render_cli)
        user = MagicMock()
        for words, value in [(['Duck', 'Hunt'], 'Duck Hunt'), ([], ''), (['1'], '1'),
                             (['0'], ''), (['Off'], '')]:
            method = host()
            method._raw_args.pargs = ['Quackbot', *words]
            self.assertEqual('admin', method.gdo_user_permission())
            user.reset_mock()
            with patch.object(method, 'param_value', return_value=user), patch.object(method, 'reply') as reply:
                method.gdo_execute()
            user.save_setting.assert_called_once_with('botgaming_host', value)
            reply.assert_called_once_with('botgaming_host_updated', (user.render_name(), value or 'off'))
