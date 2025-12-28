{
    "name": "My To-Do List",
    "version": "18.0.1.0.0",
    "category": "Productivity",
    "summary": "Custom To-Do List",
    "author": "Thanakorn",
    "license": "LGPL-3",
    "depends": ["base", "mail"],
    "data": [
        "security/ir.model.access.csv",
        "data/todo_tag_data.xml",
        "views/todo_list_views.xml",
        "views/menu.xml",
    ],
    "application": True,
    "installable": True,
}
