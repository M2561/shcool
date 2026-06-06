from odoo import models, fields, api


class classic_inheitanc(models.Model):
    _inherit = 'sale.order'
    inh_classic = fields.Many2one('courses')
    name = fields.Char()
