# Part of WPMoo Odoo Community Addons. See LICENSE file for full copyright and licensing details.

from pathlib import Path

from odoo.tests.common import TransactionCase, tagged


ADDON_ROOT = Path(__file__).resolve().parents[1]


@tagged('post_install', '-at_install', 'website_disable_ripple')
class TestWebsiteDisableRipple(TransactionCase):
    def test_setting_defaults_to_enabled(self):
        value = self.env['ir.config_parameter'].sudo().get_param(
            'website_disable_ripple.disable_website_ripple'
        )

        self.assertEqual(value, 'True')

    def test_settings_field_is_config_parameter_backed(self):
        field = self.env['res.config.settings']._fields['disable_website_ripple']

        self.assertEqual(field.config_parameter, 'website_disable_ripple.disable_website_ripple')

    def test_static_contract_files_contain_expected_hooks(self):
        manifest = (ADDON_ROOT / '__manifest__.py').read_text()
        template = (ADDON_ROOT / 'views' / 'frontend_templates.xml').read_text()
        settings = (ADDON_ROOT / 'views' / 'res_config_settings_views.xml').read_text()
        scss = (ADDON_ROOT / 'static' / 'src' / 'scss' / 'disable_ripple.scss').read_text()

        self.assertIn("'website'", manifest)
        self.assertIn("'web.assets_frontend'", manifest)
        self.assertIn('web.frontend_layout', template)
        self.assertIn('o_website_disable_ripple', template)
        self.assertIn('website_disable_ripple.disable_website_ripple', template)
        self.assertIn('website_disable_ripple_setting', settings)
        self.assertIn('o_ripple_item', scss)
        self.assertIn('o_js_ripple_effect', scss)
        self.assertIn('animation: none !important;', scss)
