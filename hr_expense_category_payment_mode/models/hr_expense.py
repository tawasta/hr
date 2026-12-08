from odoo import api, fields, models


class HrExpense(models.Model):
    _inherit = "hr.expense"

    # The core default is removed because a default is written on create and
    # would prevent the product-based compute from running.
    payment_mode = fields.Selection(
        default=None,
        compute="_compute_payment_mode",
        store=True,
        readonly=False,
        precompute=True,
    )

    @api.depends("product_id")
    def _compute_payment_mode(self):
        for expense in self:
            # An expense on a report keeps its value: Paid By is read-only
            # there and must match the other expenses of the report.
            product_payment_mode = (
                not expense.sheet_id and expense.product_id.expense_payment_mode
            )
            expense.payment_mode = (
                product_payment_mode or expense.payment_mode or "own_account"
            )
