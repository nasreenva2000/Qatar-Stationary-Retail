// Copyright (c) 2026, Nasreen and contributors
// For license information, please see license.txt

frappe.query_reports["Branch-wise Sales Report"] = {
    filters: [
        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date",
            reqd: 1,
            default: frappe.datetime.month_start()
        },
        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date",
            reqd: 1,
            default: frappe.datetime.month_end()
        },
        {
            fieldname: "warehouse",
            label: "Warehouse (Branch)",
            fieldtype: "MultiSelectList",
            get_data: function(txt) {
                return frappe.db.get_link_options("Warehouse", txt);
            }
        }
    ]
};
