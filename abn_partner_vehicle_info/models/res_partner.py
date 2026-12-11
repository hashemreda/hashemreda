from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    car_no = fields.Char(string="Car Number")
    vin_no = fields.Char(string="VIN Number")
