from odoo import models


class HrExpenseSplit(models.TransientModel):
    _inherit = "hr.expense.split"

    def _get_values(self):
        # The split writes product_id back to the expense, which would reset a
        # Paid By chosen by the user to the category default. All parts keep
        # the value of the expense being split.
        values = super()._get_values()
        values["payment_mode"] = self.expense_id.payment_mode
        return values
