# Portfolio

`portfolio/index.html` owns the eight project cards and their live links. Each card opens its website in a new tab. Keep the project list in the JSON-LD at the top of the page in sync when adding or removing cards.

`assets/portfolio.css` owns the page layout (two columns on desktop, one on mobile). `assets/portfolio.js` owns the sector filter. To hide the filter without removing it, set `data-sector-filters="false"` on the `portfolio-work` section in the page. All websites remain visible.

Project previews are local WebP files in `assets/portfolio/`, in 640 and 1280 pixel widths. They are static snapshots of the live homepages. Refresh both sizes when a client website changes. Cards use lazy loading below the first row and do not load live websites or animations.

The Portfolio entry in desktop and mobile menus lives in the shared `assets/navigation.js`. The footer link and closing CTA live in `assets/footer.js`. These update across all existing pages.

The closing section reuses the homepage four-step process, with the same heading, and the same London workspace illustration and global footer. `assets/website-process.js` is the shared animation for the homepage and portfolio. Preview images have their captured scrollbar gutters cropped off before both WebP sizes are generated.

Project cards and sector filters are alphabetical in both the HTML and the filter script; All Websites stays first. Use title case for sector labels. When updating previews, change the image version in both `src` and `srcset` to avoid stale browser screenshots.

The page uses the homepage layout and all sections from the four-step process onwards. After editing the homepage continuation, run `python3 scripts/sync-portfolio.py` to update the portfolio. It preserves the homepage process heading and corrects asset paths. The existing home feature, sector, pricing and service-card scripts are reused. Filter colours repeat the FAQ palette on hover only. Unselected tags are plain; the selected tag uses the original black fill.
