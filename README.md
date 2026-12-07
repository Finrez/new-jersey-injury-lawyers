# New Jersey Injury Lawyers P.C. — redesign proposal

A concept homepage for [new-jersey-injury-lawyers.com](https://new-jersey-injury-lawyers.com/) (Michael F. Boland, Newark NJ), built by Finrez.

**Live preview:** https://new-jersey-injury-lawyers.vercel.app · **Brand board:** https://new-jersey-injury-lawyers.vercel.app/brand/

![OG preview](og/og-preview.gif)

## Concept: Departures

The firm sits beside Newark Penn Station, and New Jersey injury claims run on fixed clocks (90 days for a public entity, two years for most lawsuits). The homepage opens on a station departures board: pick what happened to you and the amber split-flap tiles show the clock that applies, with the plain-English rule beside it. Hovering a row brings up a quiet scene behind the board. The firm's existing navy and amber become the board's own colors.

### Brand read and positioning
The writing on the current site is calm, accurate and genuinely helpful (PIP, the verbal threshold, the deadline table). The look is a billboard: hero text baked into an image, NJ-map clip art, three competing forms, a chat bubble. Peers (Garces Grabler & LeBrocq, Brandon J. Broderick, Jacoby & Meyers…) all lead with a crossed-arms attorney, a giant phone number and a "$ millions" band.

> **Positioning:** the calm explainer next to the billboards. Lead with "what happens next" and the deadline that applies to you, in plain English, with the phone number always one tap away.

## Brand refinement (proposed refresh — not the firm's current brand)
Scores (1–3): logo 1, distinctiveness 1, color 1, type 1, imagery 1, consistency 2, fit 1. **Tier: Refine** — keep the name, navy + amber and the Newark address; replace the clip-art scales and four unrelated fonts.

- **A · Departures (used on the site):** amber "NJ" split-flap tile mark; Gateway navy #0F1430, signal amber #F2A20C, amber ink #8A5300, paper #F5F1E8; Newsreader + Public Sans + Barlow Condensed.
- **B · Gateway Seal:** a faithful cleanup — even-stroke scales in a round seal, navy #1E2257.

Board: `/brand/`. A new mark needs a trademark search before the firm adopts it, and the firm's master logo files should replace the traced/coded versions.

## Composition
Hero archetype **typographic monument** (one oversized two-line question in the firm’s voice fills the first screen; the departures board lands as the next spread when it scrolls into view), page structure **magazine of spreads with a running folio** (a vertical folio on wide screens names the spread you’re in). Chosen over a full-bleed photo hero and a magazine cover, and to avoid repeating the index hero used on the previous site, because the firm's best asset is its plain-language rules, not its photos. 12-column grid; the who-pays section uses a station-line diagram, "what we do" a numbered route line, results a single oversized figure plus a ruled ledger, Michael a spec sheet.

## Audit summary (ranked)
1. **The hero is a picture of text.** "Free consultation / No fees unless we win / Call us" is a raster image; the real H1 starts ~1,100px down. Search engines, screen readers and translation can't read the pitch.
2. **Six dead "Learn More" links.** Every case card on the homepage links to `#`; nav parents "Vehicular Accidents" and "Catastrophic Injury" are `href="#"` too.
3. **Every page renders both the English and Spanish footers and three or four copies of the contact form**, with scrambled labels ("Name Text Paragraph", "Last Name Text") and a visible decoy field. Visitors see a field with a junk label above the real one.
4. Two FAQ blocks on the homepage; the second is generic third-person filler that repeats the first.
5. "Attorney Advertising / no aspect approved by the Supreme Court of NJ" appears on the attorney page but not on the homepage, which shows case results. Confirm with counsel.
6. Public email is a Gmail address; the PMB in the address reads as a virtual office. Consider a domain email.
7. "All Right Reserved" typo; footer "Nombre" link points to the sitemap; TikTok handle reads `njinjuyrylaw` (confirm).
8. Inner pages (e.g. car accidents) are generic filler ("You are not the only one who gets into an accident") compared with the strong homepage copy.
9. Hero imagery is stock (lawyer with client, man kneeling by a wreck).
10. Four unrelated font families (Lato, Roboto, Lustria, DM Sans) and two navies.

## What's in the redesign
- Departures board hero with live Newark time, split-flap animation, hover/focus scenes and links to each practice page.
- Who pays first: PIP vs. limitation on lawsuit as two tracks, the three threshold categories as tags, shared-fault and venue rules.
- What we do (three steps from the firm's own copy), results (with the co-counsel disclosure kept), Michael F. Boland spec sheet (years computed from 2015), Google rating and reviews, Newark office, six FAQs (FAQPage schema matches), and a three-step case review form (demo handler).
- Mobile tab bar: NJ tile, Call, Deadlines, Questions, Free review — scroll-spy selected states, rises in after load.
- Attorney Advertising disclaimer in the footer; Spanish links throughout.

## FLORA images (generated concept art — approve or replace before launch)
Model Nano Banana 2.1 (`t2i-elote-gateway`), 2K. Generated off-canvas in the workspace's existing Brothers Car Service project because the workspace is at its project limit: https://app.flora.ai/projects/ns703hx00ydd4ngdq0arm211s58kc2nv

| File | Use | Prompt summary |
|---|---|---|
| `img/crash-*` | Board row 1 | Two cars on a wet highway shoulder at night, amber hazards (garbled road signs blurred) |
| `img/transit-*` | Board row 2 | Empty city bus interior at blue hour |
| `img/steps-*` | Board row 3 | Worn stone apartment steps under a streetlight |
| `img/site-*` | Board row 4 | Empty construction site at dawn |
| `img/hospital-*` | Board row 5 | Empty hospital corridor at night |
| `img/home-*` | Board row 6 | Quiet kitchen, cardigan over an empty chair |
| `img/interchange-*` | Chapter break, OG background | Highway ramps in the rain, taillight trails |
| `img/platform-*` | Office band | Empty commuter platform at blue hour (generic, not Newark Penn) |
| `brand/img/flora-mark-*` | Concept B explorations | Symbol-only scales seal / gateway balance |

None of these depict the firm's clients, cases or premises. ($0.876 total.)

## Pattern references (Mobbin, structure only)
Complex Law (hero in the visitor's situation; call vs. claim-online as two paths), metic. (numbered FAQ with a direct-contact line), Notion (ruled accordion), HoneyBook (stepped inquiry form).

## Spacing, type & performance
Spacing tokens 8/12/16/24/32/48/64 with `clamp(64px,9vw,112px)` section padding. Body 1.65 line height, display 1.0–1.06, labels .1em tracking. Contrast: amber on navy 8.6:1, paper on navy 16.0:1, amber ink on paper 5.6:1, muted on paper-2 6.2:1. axe-core (WCAG 2.2 AA + best practice): **0 violations** at 1440 and 390 on the site and brand board. No horizontal overflow at 1440/390/360. Hero image preloaded (WebP 800/1600); other images lazy-loaded. One rAF scroll handler; reduced motion shows the final state.

## Notes before launch
- Confirm the facts as published: 4.9 / 34 Google reviews, results list, Top 40 Under 40 (2023), Wharton MBA expected 2027.
- Add a real portrait of Michael if he wants one (the page works without it).
- The case review form is a demo; wire it to the firm's intake (and keep the "no attorney-client relationship" line).
- The NJ split-flap mark and palette are a proposed refresh; trademark search first.
- Attorney advertising wording should be reviewed by the firm.

## Files
`index.html` · `img/` · `logo.svg` · `favicon.svg` · `apple-touch-icon.png` · `icon-192.png` · `icon-512.png` · `site.webmanifest` · `brand/` · `og/` (`og-video.html`, `og-video.mp4`, `og-image.jpg`, `og-preview.gif`) · `src/` (template + build script)

## Social preview & metadata
`og:url`, the canonical and every absolute URL point at the preview deploy (https://new-jersey-injury-lawyers.vercel.app) so Facebook and LinkedIn scrape this page and its video, not the old site. **At launch, find-and-replace `https://new-jersey-injury-lawyers.vercel.app` with `https://new-jersey-injury-lawyers.com`** in `index.html`. JSON-LD `@graph`: WebSite, WebPage, ImageObject, VideoObject, LegalService (hours, area served, founder, offer catalog), FAQPage. No review markup.

## Pass 2 (Dec 6) — pushed further, with lessons from Solis & Murphy
The Solis & Murphy redesign is the one in this series that shipped (live at solismurphylawfirm.com). What made it work, applied here:
- **Lead with the person.** Solis opens on Karen's "attorney file." Here the hero gains a commuter-ticket card for Michael F. Boland with his real portrait (from the firm's bio page), licenses, start year, office and fee terms, plus a "Hablamos español · 24 horas" validation stamp. It overlaps the headline and the next band rather than sitting in a column.
- **Proof right under the headline.** A stats row (4.9 on Google from 34 reviews · 24 hrs · $0 up front · NJ/NY/PA) and a pausable ticker of where cases go (Superior Court of New Jersey, Essex Vicinage, Division of Workers' Compensation, E.D. Pa., Hablamos español).
- **Start with where you are.** The departures board is now a pathfinder: six situations as accessible tabs (arrow/Home/End) with a detail panel — the scene, the clock, what to know, what we do first, related practice pages and "Talk about my case," which preselects the matching option in the case review form. The panel area reserves its tallest state; on phones the panel scrolls into view.
- **A story with a timeline.** Michael's section moves to a dark spread with his portrait and a five-stop path (Lock Haven economics → Pitt Law → practicing since 2015 → Top 40 Under 40, 2023 → today).
- **Bilingual entry point.** EN | ES toggle in the header (ES goes to the firm's existing Spanish site).
- OG video and image re-cut with the ticket card.

axe-core: 0 violations at 1440 and 390 after this pass. Confirm with the firm: use of the bio-page portrait, the 34-review figure, and the stats wording.

## Mobile pass (Dec 6)
- **Fixed:** every photo was rendering at its HTML height (no `height:auto`), so Michael's portrait stretched to ~900px tall on phones. Fixed globally.
- **Fixed:** the deadline board's tab list pushed its grid column past the screen, cropping the detail panel and its buttons; grid children now get `min-width:0`.
- **Hero reordered for phones:** headline → tagline → lede → Michael's ticket → stats, so the person shows up on the first or second screen. Ticket tightened (88px photo, smaller type).
- **Deadline board:** the six situations are now a swipe row of cards (`aria-orientation` switches to horizontal) with the detail panel directly below, instead of a 600px stacked list followed by the panel. The selected card scrolls into view. Panel buttons sit side by side.
- **Who pays first:** the horizontal station line becomes a dashed rail down each track.
- **Michael:** portrait capped at 220px; quote and timeline tightened; timeline cards at 78% width.
- Full-width stacked CTAs in "What we do"; smaller results figure and rating; tighter form card.
- Phone page height 13,279px → 11,951px (−10%). axe-core: 0 violations at 1440 and 390; no horizontal overflow at 390 or 360; tab bar visible at the hero, mid-page and footer.

## Motion + type pass (Dec 6)
- **Serif swapped from Newsreader to Besley** (Google Fonts, OFL), across the site, brand board and OG video. Besley is a Clarendon revival, the sturdy bracketed-slab serif of 19th-century railway timetables and station signs, which ties straight into the departures-board concept. It has moderate stroke contrast, open counters, a large x-height and a true italic that holds up at small sizes and in amber on navy. Newsreader (and Literata, tried briefly) are already used on several other sites in this series; Besley isn't used anywhere else.
- **Scroll reveals** on every section: headings wipe up from a mask; ledes, tracks, rules, cards, FAQ rows and footer columns rise with a 90ms stagger. Michael's portrait opens from an inset clip; the Newark photo band wipes down.
- **Count-ups:** the hero stats (4.9, 24 hrs), the $1,500,000+ figure, the ledger amounts and the Google rating count up when they come into view (screen readers get the final values).
- **Line draws:** the "What we do" route line draws down with the numbered stops springing in; Michael's timeline draws across with dots popping; ledger rules draw left to right.
- **Board:** switching a situation re-flips the split-flap tiles and slides the panel's photo and content in.
- **Small touches:** the Spanish stamp thunks onto the ticket after it lands; an amber underline draws under "Answering at any hour"; the highway photo drifts with scroll on desktop; buttons lift and review cards rise on hover; FAQ answers ease open.
- One rAF scroll handler (`getBoundingClientRect`), no IntersectionObserver. `prefers-reduced-motion` shows every final state; without JS everything is visible.

## Mobile menu + tab bar (Dec 6)
- **Menu icon:** the "Menu" text button is now a 48px round icon button (three bars, middle one shorter) that morphs into an X on an amber fill. `aria-label` switches Open/Close menu; `aria-expanded` stays in sync.
- **Full-screen menu:** a modal dialog that opens with a circular wipe from the button. Large numbered Besley links stagger in; the call and case-review buttons, EN | ES toggle, address and hours sit at the bottom. Page scroll locks, the tab bar and folio hide, focus moves to the first link and is trapped inside, Escape and the X close it and return focus to the button, and tapping a link closes it and jumps to the section.
- **Tab bar CTA contrast fixed:** a generic `.tabbar a` rule was overriding the amber button's text color, putting cream text on amber (about 1.9:1). The pill now renders navy on amber at 8.6:1, 16px bold, with a cream focus ring that shows against both the bar and the pill.
- Tab bar (later pass): logo removed since it is already in the header; Call · Deadlines · Questions + "Free review" pill, which now keeps its full label down to 371px.
- Header brand wraps to two lines under 560px so the menu button never pushes off-screen at 360px.
- axe-core: 0 violations at 1440 and 390 (page, tab bar and open menu); no horizontal overflow at 1440/390/360.

## Inner pages (pass 5)

The redesign now covers the full English site at the live URLs: 13 practice pages, About, Michael F. Boland, Case results, Reviews, FAQs and Contact (`/<slug>/index.html`). All pages share `assets/site.css` and `assets/site.js` (homepage-only features are guarded).

- **Practice template.** Dark hero with a "departures card" (scene photo, split-flap clock, what to know / what we do first), a sticky "On this page" rail that becomes swipe chips on phones, typed content blocks (checklists, numbered route steps, damages cards, clock cards), FAQ accordion, an "other cases and their clocks" board, and the case-review form with the matching case type preselected.
- **Hubs.** Results ledger with count-ups and the disclaimer; reviews wall (4.9 from 34 Google reviews); FAQ page with the two clocks; contact cards; Michael's profile with credentials.
- Each page has its own title, description, canonical, breadcrumbs and JSON-LD (WebPage, BreadcrumbList, FAQPage where relevant).
- Spanish pages, privacy, terms, scholarship and blog still link to the live site.
- Build: `python3 src/build.py URL && python3 src/pages.py URL`. Checked with axe-core (0 violations on the sampled pages at 1440 and 390) and for horizontal overflow at 1440/390/360 on all 20 pages.

### Content left out of the redesign (needs the firm's review)
- **Medical malpractice:** the live page gives conflicting limitation periods (three years vs two years / one year from discovery), misuses "reinstatement" and says malpractice can bring criminal charges. The redesign uses the general two-year rule with a discovery-rule note.
- **Brain injury:** contradictory statements and an outdated 2022 VA rating table were dropped.
- **Truck accidents:** "cost to bring a lawsuit" dollar ranges were dropped as unsupported.
- **Sexual harassment:** the 1998/2000 date confusion was removed.
- **Wrongful death:** the eligible-claimant list was replaced with the FAQ's statement that the personal representative brings the claim.

## Menu motion + wordmark (Dec 6)
- Every item in the full-screen menu now animates in on its own: links rise in a 50ms stagger, each divider draws left to right and each number slides in after its link. The call button, case-review button and language/address row follow in sequence. On close, items fade out quickly with no delay.
- The menu content scrolls in its own area under the top bar: a hairline draws under the header, and items fade out under a soft mask as they pass beneath it. The brand and close button stay fixed above.
- Wordmark keeps "Injury Lawyers" together on phones ("New Jersey / Injury Lawyers") in the header and footer.
- Fixed: the top strip wrapped into columns at 360px; links now stay on one line.

## Hero pass 3: Concourse (Dec 6)
- **Homepage hero is now two columns on desktop.** The headline, tagline, lede, calls to action and stats sit on the left. On the right is a live "Departures · Your clock" board listing all six situations with their split-flap clocks and the current Newark time. Every 2.8 seconds the next row lights up (an amber bar and tint) and its tiles re-flip. Cycling pauses on hover or focus, stops when the board is off-screen, and is off with reduced motion. Each row links to its practice page.
- Michael's ticket now rests on the board's tactile "platform edge" strip, tilted, with the Spanish stamp moved to its lower corner.
- **Cinematic backdrop:** the highway-interchange photo sits behind the right side, faded into navy, with a slow settle-in zoom on load.
- Headline sized down slightly (78px max) so the calls to action and stats land above the fold at 1440×900.
- **Phones:** the board becomes a single-row flip display between the lede and the ticket, cycling through the six situations.
- **Applied everywhere the hero is used:**
  - All 19 inner-page heroes get the same backdrop treatment, using the station-platform photo.
  - The OG image, video and preview GIF were re-rendered with the new board styling.
  - The pricing proposal screenshots were refreshed.
- axe-core: 0 violations at 1440 and 390; no horizontal overflow at 1440/390/360.

## Header polish (Dec 6, later)
- **Wordmark:** line spacing opened (1.05 → 1.22) with 3px above "P.C. · Newark", so descenders in "Jersey" and "Injury" no longer touch the line below. Applies to the header and footer.
- **Top strip:** the phone number and the Spanish/address links now slide down and fade in on load, staggered. An amber underline then draws under the phone number. Reduced motion shows the final state.
- **Hero:** removed the stats grid (4.9 · 24 hrs · $0 · 3 states). The rating appears in the reviews section and the other points are in the ticket and lede.
- **Breadcrumbs:** every crumb, separator and the current page now share one centered line (the current page sat higher than the links before). Checked on all 19 inner pages at 1440 and 390; each crumb row also lines up with its page's headline.
