# Service card illustrations

Service cards use the actual artwork from each service page’s `.service-art` hero. `assets/navigation.js` loads the shared card component on every page; it enhances internal service links that contain a heading. Menu and footer links are unaffected.

The six source illustrations live in `assets/service-card-art.json`. Refresh this generated file after changing a service hero:

```sh
python3 scripts/build-service-card-art.py
```

The service-page builder also refreshes this file automatically. Do not maintain separate copies of hero markup in cards.

`assets/service-card-art.css` adapts the original composition for the compact stage inside an isolated shadow root. `assets/service-card-shell.css` controls the stage spacing within existing cards. Animations pause outside the viewport and when the tab is hidden, and stop for reduced motion.

## Global updates

All homepage and sector service cards use the same shared component. Change `assets/service-card-art.css` once for illustration sizing and animation; change `assets/service-card-shell.css` once for card layout, spacing and text alignment. `assets/service-card-art.js` applies these assets everywhere and removes redundant action labels; the whole card remains a link. Do not add page-specific copies or overrides. The pricing honey divider retains its original styles in `assets/home-editorial.css`.

## Animation performance

Card markup mounts only within 200 pixels of the viewport. IntersectionObserver starts motion only while a card is actually visible; hidden tabs and reduced-motion settings pause it. There is no JavaScript frame loop. Shadow roots share a parsed stylesheet where supported, artwork scales with a transform, and fixed-size illustration hosts contain their layout and paint. ResizeObserver uses supplied dimensions rather than forcing layout reads.
