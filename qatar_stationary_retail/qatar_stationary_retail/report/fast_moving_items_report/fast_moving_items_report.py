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
            "label": "Item Code",
            "fieldname": "item_code",
            "fieldtype": "Link",
            "options": "Item",
            "width": 150
        },
        {
            "label": "Item Name",
            "fieldname": "item_name",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "Warehouse",
            "fieldname": "warehouse",
            "fieldtype": "Link",
            "options": "Warehouse",
            "width": 200
        },
        {
            "label": "Total Quantity Sold",
            "fieldname": "total_qty",
            "fieldtype": "Float",
            "width": 170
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

    # Multi Warehouse filter
    if filters.get("warehouse"):
        conditions += " AND sii.warehouse IN %(warehouse)s"
        values["warehouse"] = tuple(filters.get("warehouse"))

    query = f"""
        SELECT
            sii.item_code,
            sii.item_name,
            sii.warehouse,
            SUM(sii.qty) AS total_qty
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
            sii.item_code,
            sii.warehouse
        ORDER BY
            total_qty DESC
    """

    return frappe.db.sql(query, values, as_dict=1)
