{
    "name": "Pinout MRP BoM Section View Cleanup",
    "summary": "Clean up section/note BoM line view for variant-heavy BoMs",
    "version": "17.0.1.0.0",
    "category": "Manufacturing",
    "author": "Pinout LTD",
    "license": "Other OSI approved licence", # Apache-2.0
    "depends": [
        "mrp",
        "mrp_bom_widget_section_and_note_one2many",
    ],
    "data": [
        "views/mrp_bom_views.xml",
    ],
    "installable": True,
    "application": False,
}
