from odoo import fields, models
from odoo.tools import float_repr


class ProductProduct(models.Model):
    _inherit = "product.product"

    sequence = fields.Integer(
        default=10,
        help="Defines the order of expense products in the portal.",
    )

    portal_suggest_price = fields.Boolean(
        string="Suggest Price in Portal",
        groups="base.group_user",
        help="Fill in the suggested portal price as an editable unit price "
        "when a portal user selects this expense category.",
    )

    portal_suggested_price = fields.Float(
        string="Suggested Price",
        company_dependent=True,
        groups="base.group_user",
        digits="Product Price",
        help="Unit price suggested in the portal expense form, "
        "in the company currency.",
    )

    def _get_portal_suggested_price(self):
        """Return the unit price to suggest in the portal."""
        self.ensure_one()
        if not self.portal_suggest_price:
            return ""
        currency = self.env.company.currency_id
        price = currency.round(self.portal_suggested_price)
        if price <= 0:
            return ""
        return float_repr(price, currency.decimal_places)
