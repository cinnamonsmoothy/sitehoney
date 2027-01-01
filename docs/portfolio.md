# Our Work

`our-work/index.html` owns the eight project cards and their live links. Each card opens its website in a new tab. Keep the project list in the JSON-LD at the top of the page in sync when adding or removing cards.

`assets/portfolio.css` owns the page layout (three columns on wide desktops, two on smaller screens, one on mobile; the gallery fills the page width with side padding and centres incomplete rows. Filters with only one or two projects retain the original card sizes). `assets/portfolio.js` owns the sector filter. To hide the filter without removing it, set `data-sector-filters="false"` on the `portfolio-work` section in the page. All websites remain visible.

Project previews are local WebP files in `assets/portfolio/`, in 640 and 1280 pixel widths. They are static snapshots of the live homepages. Refresh both sizes when a client website changes. Cards use lazy loading below the first row and do not load live websites or animations.

The Our Work entry in desktop and mobile menus lives in the shared `assets/navigation.js`. The footer link and closing CTA live in `assets/footer.js`. These update across all existing pages.

The closing section reuses the homepage four-step process, with the same heading, and the same London workspace illustration and global footer. `assets/website-process.js` is the shared animation for the homepage and portfolio. Preview images have their captured scrollbar gutters cropped off before both WebP sizes are generated.

Project cards and sector filters are alphabetical in both the HTML and the filter script; All Websites stays first. Use title case for sector labels. When updating previews, change the image version in both `src` and `srcset` to avoid stale browser screenshots.

The page uses the homepage layout and all sections from the four-step process onwards. After editing the homepage continuation, run `python3 scripts/sync-portfolio.py` to update the portfolio. It preserves the homepage process heading and corrects asset paths. The existing home feature, sector, pricing and service-card scripts are reused. Filter colours repeat the same fixed five-colour palette as the website cards on hover only. Unselected tags are plain; the selected tag uses the original black fill.

The monthly plan note is one shared component in `assets/site-plan-note.js` and `assets/site-plan-note.css`. To use the same wording, style and interaction on another page, load `/assets/site-plan-note.js?v=24-7-support` with `defer` and add `<site-plan-note></site-plan-note>` inside its pricing card. The component loads its own scoped stylesheet. Edit these two shared assets to update every instance; do not copy its rendered HTML. The portfolio sync script preserves the component.

All website pricing cards now use `<site-plan-note>` (homepage, portfolio and sector pages). Each loads the same component asset. Sector page generation inherits the component from homepage pricing and includes its script. Homepage and portfolio prices also share the sector-style “From” label.

Sector pages also use the homepage delivery heading, all four timestamped steps, and `assets/website-process.js`. `assets/website-process.css` adapts the shared timeline to sector layouts while retaining each page's existing section boundaries. Sector generation sources the process markup from the homepage.

Sector process titles and descriptions live in `scripts/sector-process-content.py`. They are applied within the homepage's shared heading, four timestamped steps and animation so each sector retains relevant copy.

The timed process uses `data-timed-process` and one shared layout on homepage, Our Work and sector pages. Mobile captions stay in normal flow inside the sticky panel, so industry copy can wrap without overlap.

The gallery initially shows three websites on mobile (up to 680px) and 12 on larger screens. The centred “Show me more” button reveals another batch of the same size and hides when all matching results are visible. Changing sectors or crossing the mobile breakpoint resets the batch. With JavaScript unavailable all cards remain accessible.

The shared bee flight path, smoothing and four reveal thresholds come from release 4855469. Scroll progress uses the sticky panel height, matching its stable svh layout while Safari’s address bar moves. All pages use this same asset.

The public page is `/our-work/`. The former `/portfolio/` URL redirects visitors to the new page. Keep asset names such as `portfolio.css` and the `portfolio/` preview image folder as internal implementation names.

Website card browser bars repeat only this fixed five-colour palette: yellow `#ffc901`, pink `#f58acb`, periwinkle `#98a5f5`, teal `#12b4a2`, and coral `#ff7051`. These match the delivery section background and its four numbered steps. Keep future cards and filter hover colours on this same five-colour cycle.
