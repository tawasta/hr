from odoo.http import request

from odoo.addons.hr_expense_portal.controllers.main import HrExpenseCustomerPortal

# Note: these dicts contain no status names. They only tell which status each of
# hr_expense_portal's dropdown filters shows: its filter keys do not always match the
# status values (e.g. "to_submit" shows "draft").

# Expense report list (/my/expense-reports): filter key -> report status
SHEET_FILTER_STATES = {
    "to_submit": "draft",
    "submitted": "submit",
    "approved": "approve",
    "posted": "post",
    "done": "done",
    "refused": "cancel",
}

# Expense list (/my/expenses): filter key -> expense status
EXPENSE_FILTER_STATES = {
    "to_report": "draft",
    "to_submit": "reported",
    "submitted": "submitted",
    "approved": "approved",
    "done": "done",
    "refused": "refused",
}


class HrExpenseCustomerPortalSeparateStateNames(HrExpenseCustomerPortal):
    """Show the portal status names in the status filters of the expense pages.

    Only the filter labels change; the filters and their domains stay as
    hr_expense_portal defines them.
    """

    def _expense_searchbar_filters(self):
        filters = super()._expense_searchbar_filters()
        # Expense statuses that follow a report status take that status's name;
        # "draft" (not on a report) keeps its backend name
        state_names = request.env["hr.expense"]._get_portal_state_names()
        return self._relabel_state_filters(filters, EXPENSE_FILTER_STATES, state_names)

    def _sheet_searchbar_filters(self):
        filters = super()._sheet_searchbar_filters()
        state_names = request.env[
            "hr.expense.sheet.portal.state"
        ]._get_portal_state_names()
        return self._relabel_state_filters(filters, SHEET_FILTER_STATES, state_names)

    def _relabel_state_filters(self, filters, filter_states, state_names):
        """Replace the label of each status filter with that status's name.

        :param filters: hr_expense_portal's filters, {key: {"label", "domain"}}
        :param filter_states: {filter key: status}, one of the dicts above
        :param state_names: {status: name} from the configuration
        """
        for filter_key, state in filter_states.items():
            # Another module may have removed the filter
            if filter_key in filters:
                filters[filter_key]["label"] = state_names[state]
        return filters
