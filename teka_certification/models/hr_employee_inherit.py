from odoo import models, fields


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    certification_ids = fields.One2many(
        'hr.production.certification',
        'employee_id',
        string="Production Certifications"
    )