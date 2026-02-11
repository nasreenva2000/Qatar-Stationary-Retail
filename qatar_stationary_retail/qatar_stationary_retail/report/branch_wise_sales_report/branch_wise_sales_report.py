# Copyright (c) 2026, Nasreen
# For license information, please see license.txt

import frappe

def execute(filters=None):
    filters = filters or {}
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        {
            "label": "Warehouse",
            "fieldname": "warehouse",
            "fieldtype": "Link",
            "options": "Warehouse",
            "width": 220
        },
        {
            "label": "Total Quantity",
            "fieldname": "total_qty",
            "fieldtype": "Float",
            "width": 150
        },
        {
            "label": "Invoice Count",
            "fieldname": "invoice_count",
            "fieldtype": "Int",
            "width": 150
        },
        {
            "label": "Total Sales Amount",
            "fieldname": "total_sales",
            "fieldtype": "Currency",
            "width": 180
        }
    ]


def get_data(filters):

    conditions = ""
    values = {}

    # Date filter
    if filters.get("from_date") and filters.get("to_date"):
        conditions += """
            AND si.posting_date BETWEEN %(from_date)s AND %(to_date)s
        """
        values["from_date"] = filters.get("from_date")
        values["to_date"] = filters.get("to_date")

    # Multi Warehouse filter (correct way)
    if filters.get("warehouse"):
        conditions += " AND sii.warehouse IN %(warehouse)s"
        values["warehouse"] = tuple(filters.get("warehouse"))

    query = f"""
        SELECT
            sii.warehouse AS warehouse,
            SUM(sii.qty) AS total_qty,
            COUNT(DISTINCT si.name) AS invoice_count,
            SUM(sii.base_amount) AS total_sales
        FROM
            `tabSales Invoice` si
        INNER JOIN
            `tabSales Invoice Item` sii
            ON sii.parent = si.name
        WHERE
            si.docstatus = 1
            AND si.is_return = 0
            {conditions}
        GROUP BY
            sii.warehouse
        ORDER BY
            sii.warehouse
    """

    return frappe.db.sql(query, values, as_dict=1)
