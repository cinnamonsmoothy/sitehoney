# Sector pages

Run `python3 scripts/build-industries.py` to build all 14 sector pages from the shared template. Copy for Garages & Mechanics and News & Media lives in `scripts/sector-additions.py`, including FAQs and generic industry use cases. All sector-specific timestamped steps live in `scripts/sector-process-content.py`.

The new public paths are `/industries/garages-mechanics/` and `/industries/news-media/`. Garages & Mechanics covers independent workshops, mobile mechanics, tyre specialists and MOT centres; its H1 uses the shorter Mechanic label. News & Media uses the same name in its hero, metadata and navigation.

The dropdown is generated alphabetically and the shared navigation sorts it before making the mobile copy. The footer sorts its sector directory alphabetically and splits it into consecutive halves for its two columns.

Homepage sector cards include both additions; run `python3 scripts/sync-portfolio.py` after homepage continuation changes to update Our Work. That page lives at `our-work/index.html`.

New illustrations were made using the built-in image_gen tool. The original PNGs and responsive WebPs live at `assets/illustrations/neobrutalist-people/sectors/13_Garage*` and `14_Media_and_Entertainment*`. Final generation prompts are in `docs/sector-illustration-prompts.json`.

Reference content was read from https://gbdiscounttyres.co.uk/ and https://tikpan.tv/. Garage quote tools, vehicle lookup, media feeds, publishing and players are described as separately agreed features, rather than blanket inclusions in the base build. Client names, screenshots, links and case studies are reserved for Our Work and must not appear on sector pages.

The desktop sector dropdown uses two columns with seven entries in each, reading alphabetically down the first column and then the second. Its row count is computed from the shared menu entries so the halves stay balanced as sectors are added. It has no internal scroll. Hero arches and typography reuse the existing sector layout.

Artwork revision: the two live illustrations now use `13_Garage-v2` and `14_Media_and_Entertainment-v2` PNG/480px/800px WebP files in the same sector artwork folder. These were edited with the built-in image_gen tool against the existing Trades and Recruitment illustrations to match longer legs, thin contours, outlined floors, clothing, shoes, heads and palette. Revision prompts are in `docs/sector-illustration-revisions.json`. Earlier drafts remain available but are not referenced by pages.

Current artwork: `13_Garage-v3` and `14_Media_and_Entertainment-v3` (PNG and 480px/800px WebP). These keep the original crouching garage mechanic, attached normal car wheel and seated media presenter. They refine the line weight and leg proportions, add the outlined floor edge and give the studio light a continuous floor stand. The built-in image_gen edit prompts are in `docs/sector-illustration-corrections.json`. Earlier drafts are retained but not used by the site.

News & Media now targets independent publishers, local newsrooms and broadcasters, with tailored article, topic, publishing and editorial-contact copy. The former `/industries/media-entertainment/` path redirects to `/industries/news-media/`. The Our Work tag is also News & Media.

`assets/industries.js` fits sector heading widths as before, then normalises the visible gap between every pair of H1 lines. The shared responsive gap is set by the H1 row-gap in `assets/industries.css` (16px on mobile, up to 26px on desktop). Glyph ascent and descent are measured to compensate for different font sizes and descenders. This runs only at setup, font readiness and resize, never on scroll.

Moving banners are kept in sync by `sync_sector_banners` in `scripts/build-sector-pages.py`, using each additional sector's `banner_copy` and artwork fields. Both the homepage and Our Work contain 14 unique cards, including Garage and News & Media. `assets/sectors.js` initialises each banner independently and reuses the existing looping and visibility behaviour.

The Garage sector is now Garages & Mechanics at `/industries/garages-mechanics/`, with a Mechanic H1 and broader repairs, servicing and mobile mechanic copy. `/industries/garage/` redirects there. Menus, the footer and moving banner labels are generated from the new sector name.

The four-step process uses the homepage markup, website-process.css and website-process.js. Service-only timeline selectors exclude industry pages. Industry copy lives in sector-process-content.py; never add separate sector timing, positioning or spacing rules. Scroll progress uses the stable sticky panel height rather than Safari’s changing innerHeight.
