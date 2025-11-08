from odoo import models, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    @api.depends('line_ids.tax_ids', 'line_ids.tax_line_id', 'line_ids.tax_base_amount')
    def _compute_tax_totals(self):
        """Override to ensure tax_totals always returns a dict, not boolean"""
        super()._compute_tax_totals()
        for move in self:
            if isinstance(move.tax_totals, bool):
                move.tax_totals = {}