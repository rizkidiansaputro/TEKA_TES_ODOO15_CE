from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    operator_id = fields.Many2one(
        'hr.employee',
        string="Operator"
    )

    @api.onchange('operator_id')
    def _onchange_operator_certification(self):
        if not self.operator_id or not self.bom_id:
            return

        # Ambil semua Work Center dari BoM Operations
        workcenters = self.bom_id.operation_ids.mapped('workcenter_id')

        if not workcenters:
            return

        for wc in workcenters:
            certification = self.env['hr.production.certification'].search([
                ('employee_id', '=', self.operator_id.id),
                ('workcenter_id', '=', wc.id),
                ('date_start', '<=', date.today()),
                ('date_end', '>=', date.today()),
            ], limit=1)

            if not certification:
                raise ValidationError(
                    f"Operator {self.operator_id.name} "
                    f"does not have valid certification for Work Center: {wc.name}"
                )