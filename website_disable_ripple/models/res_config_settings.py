# Part of WPMoo Odoo Community Addons. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    disable_website_ripple = fields.Boolean(
        string='Disable frontend ripple effect',
        config_parameter='website_disable_ripple.disable_website_ripple',
        default=True,
    )
