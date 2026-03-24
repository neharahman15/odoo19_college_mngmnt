from odoo import fields,models

class Contact(models.Model):

    _inherit = "res.partner"

    block_customer=fields.Boolean(string="blocked Customer")



