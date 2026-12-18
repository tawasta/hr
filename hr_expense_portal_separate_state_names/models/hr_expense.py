from odoo import api, fields, models

# The report status that each expense status follows (hr.expense._compute_state).
# "approved" covers both approved and posted reports: approved is used for it.
EXPENSE_SHEET_STATES = {
    "reported": "draft",
    "submitted": "submit",
    "approved": "approve",
    "done": "done",
    "refused": "cancel",
}


class HrExpense(models.Model):
    _inherit = "hr.expense"

    portal_state_name = fields.Char(
        string="Portal Status",
        compute="_compute_portal_state_name",
    )
    portal_state_badge_class = fields.Char(
        string="Portal Status Badge Class",
        compute="_compute_portal_state_badge_class",
    )

    @api.depends("state", "sheet_id.portal_state_name")
    @api.depends_context("lang")
    def _compute_portal_state_name(self):
        state_names = self._get_portal_state_names()
        for expense in self:
            # An expense shows the same status name as its report
            expense.portal_state_name = expense.sheet_id.portal_state_name or (
                state_names.get(expense.state)
            )

    @api.depends("sheet_id.portal_state_badge_class")
    def _compute_portal_state_badge_class(self):
        for expense in self:
            # An expense shows the same badge colour as its report. Without a
            # report it keeps hr_expense_portal's colour for an unreported expense.
            expense.portal_state_badge_class = (
                expense.sheet_id.portal_state_badge_class or "text-bg-secondary"
            )

    @api.model
    def _get_portal_state_names(self):
        """Return {expense state: portal name} in the current language.

        A status that follows a report status gets that status's portal name,
        the others keep their backend name.
        """
        state_names = dict(self._fields["state"]._description_selection(self.env))
        sheet_state_names = self.env[
            "hr.expense.sheet.portal.state"
        ]._get_portal_state_names()
        for expense_state, sheet_state in EXPENSE_SHEET_STATES.items():
            state_names[expense_state] = sheet_state_names[sheet_state]
        return state_names
