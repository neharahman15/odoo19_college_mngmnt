
from odoo import api,fields,models
from datetime import datetime
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):

    _inherit = "sale.order"

    mobile=fields.Char(related='partner_id.phone',string="phone")

    quantity=fields.Float(string="Quantity")

    repeat_customer=fields.Boolean(string="Repeat Customer")

    sale_order_count=fields.Integer(compute="_compute_so_count")


    @api.onchange('order_line')
    def _onchange_order_line(self):
        """get quantity based on order line"""
        for rec in self:
            sum=0
            for i in rec.order_line:
                sum+=i.product_uom_qty
            rec.quantity=sum


    def action_confirm(self):

        for rec in self:
            if rec.date_order < datetime.today():
                raise ValidationError(
                    f"order date cannot be before today"
                )

            rec.repeat_customer=bool(self.search([
                ('partner_id','=',self.partner_id),
                ('state','=','sale')
                ]))

            if rec.partner_id.block_customer == True:
                 raise ValidationError(
                f"customer blocked"
            )
                
        return super().action_confirm()

        

    def _compute_so_count(self):

        for rec in self:
            rec.sale_order_count = self.env['sale.order'].search_count([
            ('partner_id','=',self.partner_id),
            ('state','=','sale')
        ])


    def action_view_sale_order(self):

        return {
            "type": "ir.actions.act_window",
            "res_model": "sale.order",
            "domain": [('partner_id', '=', self.partner_id.id),
                        ('state','=','sale')],
            "context": {"create": False, 'default_move_type': 'out_invoice'},
            "name": "Sale Orders",
            'view_mode': 'list,form',
        }




    
            
    
        
    

        





