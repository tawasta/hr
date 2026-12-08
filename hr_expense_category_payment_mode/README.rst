.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

===============================================
Expenses: Paid By default from expense category
===============================================

* Adds a "Default Paid By" field (Employee / Company) to expense categories.
* When an expense category is selected on an expense, its "Paid By" is set
  from the category. The user can still change it.
* Expenses that are already on an expense report keep their "Paid By".
* Categories without a default keep the standard behaviour
  (Employee (to reimburse)).
* Splitting an expense keeps its "Paid By" on all the split parts.
* Existing expenses are not changed when the module is installed.

Configuration
=============
* Expenses > Configuration > Expense Categories: set "Default Paid By"
  on the categories that should default to Employee or Company.

Usage
=====
* Create an expense and select the category: "Paid By" follows the category.

Known issues / Roadmap
======================
* Writing the category of an expense that is not on a report (for example
  an import update with a category column) sets "Paid By" from the category
  again, even if the category did not change.
* A saved default for "Paid By" (Set Default in developer mode) overrides
  the category default. Remove it to use this module.

Credits
=======

Contributors
------------

* Jarmo Kortetjärvi <jarmo.kortetjarvi@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy.
