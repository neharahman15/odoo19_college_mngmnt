from odoo import models, fields,api

class EstateProperty(models.Model):
    _name = "estate.property"  #(db table estate_property created. refer everything using estate.property)
    _description = "Estate Property" #(Display name of the model)

    name = fields.Char(string="Title", required=True)
    description = fields.Text()

    living_area = fields.Integer(string="living area")
    bedrooms =fields.Integer()
    garden =fields.Boolean()

    status = fields.Selection(
        [
            ('new','New'),
            ('sold','Sold'),
        ]
    )
    type_id=fields.Many2one('estate.property.type',string="Type")
    tag_id=fields.Many2many('estate.tag',string="Tag")
    customer_id = fields.Many2one(
        "estate.property.customer",
        string="customer",
        ondelete="set null"
    )

    facades = fields.Integer(string="Facades")

    garage = fields.Boolean(string="Garage")
    garden_area = fields.Integer(string="Garden Area (sqm)")
    garden_orientation = fields.Selection(
        [
            ('north', 'North'),
            ('south', 'South'),
            ('east', 'East'),
            ('west', 'West'),
        ],
        string="Garden Orientation"
    )
    total_area=fields.Integer(
        string="Total Area",
        compute="_compute_total_area"
    )
    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = (record.living_area or 0) + (record.garden_area or 0)


    offer_ids = fields.One2many(
    "estate.property.offer",
    "property_id",
    string="Offers"
)




class EstatePropertyType(models.Model):
  
    _name="estate.property.type"
    _description ="Estate Property Type"

    name=fields.Char(required=True)

    
class EstateTag(models.Model):
    _name="estate.tag"
    _description ="Estate Tags"

    name=fields.Char()


class EstatePropertyCustomer(models.Model):
    _name = "estate.property.customer"
    _description = "Property customer"

    name = fields.Char(required=True)
    adress = fields.Char()
    

    property_id = fields.One2many(
        "estate.property",
        "customer_id",
        string="Property"
        
    )


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description="Estate Offer"

    amount = fields.Float(required=True)

    property_id = fields.Many2one(
        "estate.property",
        string="Property",
        required=True
    )
