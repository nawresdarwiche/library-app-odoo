{
"name": "Library Members",
"license": "AGPL-3",
"description": "Manage members borrowing books.",
"author": "Darwiche Nawres ",
"depends": ["library_app", "mail"],
"application": False,
"data": [
"security/ir.model.access.csv",
"views/member_view.xml",
"views/library_menu.xml",
"views/book_list_template.xml",
],
}