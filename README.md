# Pinout MRP BoM Section View Cleanup

Odoo 17 addon that cleans up the inline section/note BoM line list added by
`mrp_bom_widget_section_and_note_one2many`.

## Features

- Hide technical columns from the `Components and sections` BoM tab.
- Keep the practical columns visible: handle, component, description/section/note
  text, quantity, UoM, and Apply on Variants.
- Move Operation and Manual Consumption to optional hidden columns.
- Fix `display_type` visibility conditions for section and note lines.
- Leave models, BoM calculations, stock, and manufacturing behavior unchanged.

## Dependencies

- mrp
- mrp_bom_widget_section_and_note_one2many

## Installation

Add the module to an Odoo addons path, update the Apps list, and install
Pinout MRP BoM Section View Cleanup.

## Usage

Open a Bill of Materials and use the `Components and sections` tab. The original
`Components` tab remains unchanged, while the section/note list is reduced to the
columns normally needed for variant-heavy BoMs.

## License

Apache-2.0
