
{
    "name": "Library_App",
    "summary": "Manage library catalog and book lending.",
    "author": "My Company",
    # "license": "AGPL-3",
    #"website": "https://isetsf.rnu.tn"
    #            "/Odoo-15-Development-Essentials",
    "version": "18.0.1.0.0",
    "license": "AGPL-3",
    "depends": ["base"],
    "application": True,
    "data": [
       "views/library_book.xml",
       "security/library_security.xml",
        "security/ir.model.access.csv",
        "views/library_menu.xml",
        "views/book_view.xml",
        "views/book_list_template.xml",
            ],
   "category": "Services/Library", 
}
