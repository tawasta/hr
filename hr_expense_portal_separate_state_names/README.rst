.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=========================================
HR Expense Portal - Separate Status Names
=========================================

* Enables giving each expense report status a separate name for portal users.
  For example, the backend status "Draft" can be shown on the portal as
  "Submitted".
* The names are used on the portal's expense report list, expense list and
  expense page. A single expense shows the name of its parent report's 
  status. An expense that is not on any report keeps its normal status name.
* Each portal name also sets the colour of the status badge, so statuses with
  the same portal name can share a colour. 

Configuration
=============
* Go to **Expenses -> Configuration -> Portal Status Names** and create a
  name mapping for each status that needs a different name on the portal.

Usage
=====
* Just log in as a Portal user with the appropriate rights, and open the expense
  list to see new states.

Known issues / Roadmap
======================
* Status-change e-mails of ``hr_expense_sheet_status_message`` have their own
  fixed texts and are not changed by this module.

Credits
=======

Contributors
------------

* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy.
