from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    expense_payment_mode = fields.Selection(
        selection=[
            ("own_account", "Employee (to reimburse)"),
            ("company_account", "Company"),
        ],
        string="Default Paid By",
        help="Paid By value proposed for new expenses of this category. "
        "Leave empty to keep the standard behaviour.",
    )
