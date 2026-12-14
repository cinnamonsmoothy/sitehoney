# Global footer

`assets/footer.js` owns all footer markup, copy, service and sector links, the year and page-specific WhatsApp messages. `assets/footer.css` owns all footer styling, including the closing CTA. Edit these two files to update every page. Do not copy footer HTML or add page-specific footer rules.

Existing pages and the service/sector generators load the same component:

```html
<link rel="stylesheet" href="/assets/footer.css?v=sector-cta-divider">
<!-- At the end of the page content: -->
<site-footer></site-footer>
<script src="/assets/footer.js?v=sector-cta-divider"></script>
```

The shared navigation script also loads the footer automatically when a future page has not mounted it explicitly. The component guards against duplicate instances. For the best initial rendering, use the explicit stylesheet and component mount in new page templates.

When adding a new service or sector, update the corresponding list in `assets/footer.js`. That link then appears on every page without regenerating page HTML. Sector names in that list also determine the footer WhatsApp message.
