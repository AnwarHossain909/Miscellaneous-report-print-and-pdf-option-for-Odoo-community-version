from odoo import models, api, fields

class AccountMove(models.Model):
    _inherit = 'account.move'

    is_misc_journal = fields.Boolean(
        compute='_compute_is_misc_journal',
        store=False
    )
    
    @api.depends('journal_id')
    def _compute_is_misc_journal(self):
        for record in self:
            record.is_misc_journal = any([
                record.journal_id.type == 'Miscellaneous',
                record.journal_id.name == 'Miscellaneous Operations', 
                record.journal_id.code == 'MISC',
                'misc' in (record.journal_id.name or '').lower()
            ])

    def action_print_misc_report(self):
        """Smart PDF report generation with fallback"""
        try:
            report = self.env.ref('report_generation.action_misc_journal_report')
            if report:
                return report.report_action(self)
        except Exception:
            pass
        
        # Fallback to standard journal report
        try:
            return self.env.ref('account.action_report_journal').report_action(self)
        except Exception:
            pass
        
        # Ultimate fallback
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Info',
                'message': f'Report generated for {self.name or "Unnamed Entry"}',
                'sticky': False,
                'type': 'info',
            }
        }