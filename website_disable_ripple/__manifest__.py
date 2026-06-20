# Part of WPMoo Odoo Community Addons. See LICENSE file for full copyright and licensing details.

{
    'name': 'Website Disable Ripple',
    'version': '19.0.1.0.0',
    'category': 'Website',
    'summary': 'Disable the Odoo website frontend ripple animation',
    'author': 'WPMoo',
    'website': 'https://www.wpmoo.org',
    'license': 'LGPL-3',
    'depends': [
        'website',
    ],
    'data': [
        'data/ir_config_parameter.xml',
        'views/res_config_settings_views.xml',
        'views/frontend_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'website_disable_ripple/static/src/scss/disable_ripple.scss',
        ],
    },
    'application': False,
    'installable': True,
}
