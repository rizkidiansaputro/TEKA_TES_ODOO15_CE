from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

class HrProductionCertification(models.Model):
    _name = 'hr.production.certification'
    _description = 'Production Employee Certification'

    name = fields.Char(string="Certification Name", required=True)
    employee_id = fields.Many2one('hr.employee', string="Employee", required=True)
    workcenter_id = fields.Many2one('mrp.workcenter', string="Work Center", required=True)
    date_start = fields.Date(string="Valid From", required=True)
    date_end = fields.Date(string="Valid Until", required=True)

    state = fields.Selection([
        ('valid', 'Valid'),
        ('expired', 'Expired')
    ], compute="_compute_state", store=True)

    @api.depends('date_end')
    def _compute_state(self):
        today = fields.Date.today()
        for rec in self:
            if rec.date_end and rec.date_end < today:
                rec.state = 'expired'
            else:
                rec.state = 'valid'
            
    @api.constrains('date_start', 'date_end')
    def _check_date(self):
        for rec in self:
            if rec.date_start and rec.date_end:
                if rec.date_end < rec.date_start:
                    raise ValidationError(
                        "End Date must be greater than Start Date."
                    )