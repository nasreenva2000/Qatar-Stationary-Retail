import frappe

@frappe.whitelist(allow_guest=True)
def get_stock_balance(item_code=None, warehouse=None):

    if not item_code or not warehouse:
        frappe.throw("Item Code and Warehouse are required")

    qty = frappe.db.get_value(
        "Bin",
        {
            "item_code": item_code,
            "warehouse": warehouse
        },
        "actual_qty"
    )

    return {
        "item_code": item_code,
        "warehouse": warehouse,
        "stock_qty": qty or 0
    }


######{{base_url}}/api/method/qatar_stationary_retail.api.get_stock_balance?item_code=Ball Pen&warehouse=Doha – Stores - QSG