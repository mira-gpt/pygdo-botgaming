import unittest
from unittest.mock import MagicMock, patch

from gdo.botgaming.module_botgaming import module_botgaming
from gdo.botgaming.method.host import host
from gdo.base.Application import Application
from gdo.base.Render import Mode


class BotGamingTest(unittest.TestCase):
    def test_registry_only_accepts_persisted_enabled_users(self):
        self.assertFalse(module_botgaming.is_game_host(None))
        user = MagicMock()
        user.is_persisted.return_value = False
        self.assertFalse(module_botgaming.is_game_host(user))
        user.get_setting_value.assert_not_called()
        user.is_persisted.return_value = True
        user.get_setting_value.return_value = False
        self.assertFalse(module_botgaming.is_game_host(user))
        user.get_setting_value.return_value = True
        self.assertTrue(module_botgaming.is_game_host(user))
        user.get_setting_value.assert_called_with('botgaming_host')

    def test_host_method_is_admin_only_and_persists_opt_in(self):
        Application.mode(Mode.render_cli)
        method = host()
        user = MagicMock()
        self.assertEqual('admin', method.gdo_user_permission())
        with patch.object(method, 'param_value', side_effect=lambda key: {'user': user, 'enabled': True}[key]), \
             patch.object(method, 'reply'):
            method.gdo_execute()
        user.save_setting.assert_called_once_with('botgaming_host', '1')
