# Pharmac Drugs Pvt. Ltd.

The supplied portfolio sheets are the source of the 57 current entries. The website opens at `dist/index.html` with no installation. Images, fonts and the catalogue are local. Embedded maps and the external social, phone, email and WhatsApp links need their respective services.

## Deploy

Upload the extracted repository contents to GitHub. The existing Netlify publish directory is `dist`, with no build command. Set up Netlify Forms detection and the notification recipient for the business-enquiry form. Test delivery after deployment. The ChatGPT preview and offline version prepare a draft in the visitor's email app instead. Nothing is sent until the visitor sends that email.

The sitemap uses www.pharmacdrugs.com. Update the host in the generator and robots.txt if the public domain changes. The original route names and prior product routes redirect on Netlify. Unlisted variants lead to the current catalogue.

## Edit

- Edit the single product source in `dist/data/products.json`. Order in this file is the all-products display order.
- Update department lists in `templates/department-order.json` and the corresponding department names on products when the approved mapping changes. The four department pages retain the old menu order. Paediatrics is enquiry only.
- Set a product's image to its verified local file path relative to dist. Where no applicable pack is available, the product's artwork from the latest sheets is used.
- The generator, local CSS and local JavaScript are in `scripts/build_site.py`, `dist/assets/css` and `dist/assets/js`. Regenerate with Python 3 using `python3 scripts/build_site.py`. The current HTML files are already built.

## Editorial sign-off

Check final company text and certificate validity before public launch. The source's seven-year reference is now dated from 2015. The duplicate innovation statement was replaced with the company's existing commitment to improving products and services. The header spelling is Orthopaedics.

Review the exact composition wording for Zoxibiya Gel, Oxxocal-Plus, Nuromac-OD, Toxolax and Oxetech-S. Their pages use abbreviated descriptions pending clarification. The source transcription is retained for editing. The comparative statement for BSLPRO has been omitted. Confirm the category placement of new variants before adding them to the specialty pages. The approved product labels remain the authority for any product information.
