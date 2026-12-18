from odoo import api, fields, models

from .hr_expense_sheet_portal_state import FALLBACK_BADGE_COLOR


class HrExpenseSheet(models.Model):
    _inherit = "hr.expense.sheet"

    portal_state_name = fields.Char(
        string="Portal Status",
        compute="_compute_portal_state_name",
    )
    portal_state_badge_class = fields.Char(
        string="Portal Status Badge Class",
        compute="_compute_portal_state_badge_class",
    )

    @api.depends("state")
    @api.depends_context("lang")
    def _compute_portal_state_name(self):
        state_names = self.env[
            "hr.expense.sheet.portal.state"
        ]._get_portal_state_names()
        for sheet in self:
            sheet.portal_state_name = state_names.get(sheet.state)

    @api.depends("state")
    def _compute_portal_state_badge_class(self):
        badge_colors = self.env[
            "hr.expense.sheet.portal.state"
        ]._get_portal_state_badge_colors()
        for sheet in self:
            badge_color = badge_colors.get(sheet.state, FALLBACK_BADGE_COLOR)
            sheet.portal_state_badge_class = f"text-bg-{badge_color}"
