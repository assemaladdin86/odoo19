# -*- coding: utf-8 -*-
{
    "name": "Invoice 80mm Thermal Receipt",
    "summary": "Print customer invoices as POS-style 80mm thermal receipts",
    "version": "19.0.1.0.0",
    "category": "Accounting/Accounting",
    "author": "Pavo Tech",
    "website": "https://www.pavo-tech.com",
    "license": "LGPL-3",
    "depends": ["account"],
    "data": [
        "data/report_paperformat.xml",
        "report/invoice_receipt_templates.xml",
    ],
    "installable": True,
    "application": False,
}
