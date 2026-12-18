from odoo import api, fields, models

# The badge colour hr_expense_portal gives each report status. Used as the default
# colour of a portal name, and for statuses without one. Keep in step with the
# badge classes of hr_expense_portal's portal_my_expense_reports template.
DEFAULT_BADGE_COLORS = {
    "draft": "secondary",
    "submit": "info",
    "approve": "primary",
    "post": "warning",
    "done": "success",
    "cancel": "danger",
}
# hr_expense_portal's badge colour for any other status
FALLBACK_BADGE_COLOR = "light"


class HrExpenseSheetPortalState(models.Model):
    _name = "hr.expense.sheet.portal.state"
    _description = "Expense Report Portal Status Name"

    state = fields.Selection(
        selection="_selection_state",
        string="Status",
        required=True,
    )
    name = fields.Char(
        string="Portal Name",
        required=True,
        translate=True,
        help="Status name shown to portal users instead of the backend name.",
    )
    badge_color = fields.Selection(
        selection=[
            ("primary", "Primary"),
            ("secondary", "Secondary"),
            ("info", "Info"),
            ("success", "Success"),
            ("warning", "Warning"),
            ("danger", "Danger"),
            ("light", "Light"),
        ],
        compute="_compute_badge_color",
        store=True,
        readonly=False,
        required=True,
        help="Color of the status badge on the portal. The colors follow the "
        "website theme.",
    )

    _sql_constraints = [
        (
            "state_uniq",
            "unique(state)",
            "Each status can have only one portal name.",
        ),
    ]

    @api.model
    def _selection_state(self):
        # Read from the field so that statuses added by other modules are included
        return (
            self.env["hr.expense.sheet"]
            ._fields["state"]
            ._description_selection(self.env)
        )

    @api.depends("state")
    def _compute_badge_color(self):
        # Only a default: pre-fill the colour hr_expense_portal uses for the status
        for record in self:
            record.badge_color = DEFAULT_BADGE_COLORS.get(
                record.state, FALLBACK_BADGE_COLOR
            )

    @api.model
    def _get_portal_state_names(self):
        """Return {state: name} in the current language.

        A status without a configured portal name keeps its backend name.
        """
        state_names = dict(self._selection_state())
        state_names.update({record.state: record.name for record in self.search([])})
        return state_names

    @api.model
    def _get_portal_state_badge_colors(self):
        """Return {state: badge colour}.

        A status without a configured portal name keeps hr_expense_portal's colour.
        Use FALLBACK_BADGE_COLOR for a status missing from the result.
        """
        badge_colors = dict(DEFAULT_BADGE_COLORS)
        badge_colors.update(
            {record.state: record.badge_color for record in self.search([])}
        )
        return badge_colors
