# API contract

`openapi.json` is the subset of the platform API this module serves (FastAPI, JSON, every path under `/api`). Auth is a bearer session token; the role each endpoint needs is named in its summary or enforced by its dependency (Owner, Designer, Consultant, Front desk, Estimator). Meeting / TV endpoints never return amounts.

| Method | Path | What it does |
|---|---|---|
| `GET` | `/api/area-types` | Canonical area types (Owner-editable): name, suited catalogue families, default size |
| `POST` | `/api/area-types` | Owner: add an area type (its three room styles start Missing) |
| `PATCH` | `/api/area-types/{code}` | Owner: rename an area type or change the designs suited to it (code never changes) |
| `POST` | `/api/auth/login` | Sign in with email + password; sets the httpOnly session cookie |
| `POST` | `/api/auth/logout` | End session |
| `GET` | `/api/auth/me` | Current staff member |
| `POST` | `/api/auth/password` | Change my password; ends my other sessions |
| `GET` | `/api/auth/session` | REL3: the signed-in staff member, or {user: null} with 200 when signed out (no 401 console noise on public pages) |
| `GET` | `/api/bands` | Price bands per catalogue family × level (paise), version, reviewed flag, unbanded count, AI log and override audit |
| `POST` | `/api/bands/classify` | Classify catalogue in the background (unbanded products only; locked overrides skipped); poll GET /api/bands/jobs/{id} |
| `GET` | `/api/bands/families` | Families with a chosen look (for the Estimator breakdown view) |
| `GET` | `/api/bands/jobs/{jid}` | Classify-catalogue progress |
| `GET` | `/api/bands/queue` | Estimator review queue: AI placements below 0.6 confidence, not yet overridden |
| `GET` | `/api/book/families/{fid}` | BOOK1: the family's book 'Your beautiful home as imagined' — cover, Your home, a spread per room in flat order (or 'We'll design this room together next'), Your palette, Inspirations you loved, closing. No prices |
| `GET` | `/api/book/families/{fid}/pdf` | BOOK1: 'Download book' — the same pages as an A4 landscape PDF with print-quality pictures and page numbers (frozen selection PDFs are untouched) |
| `GET` | `/api/book2/options/{fid}` | BOOK2 staff: Book options for this family + flat — chapters on/off (order fixed) and cover photo choices |
| `PUT` | `/api/book2/options/{fid}` | BOOK2 staff: save Book options (unknown chapter keys refused; all on = the defaults, stored nothing) |
| `GET` | `/api/book2/{sid}/book` | BOOK2: the current VV book as a Draft (built on request; never stored, versioned or shared) |
| `GET` | `/api/book2/{sid}/draft.pdf` | BOOK2 staff: the Draft book as a PDF (built in a threadpool; every page marked Draft) |
| `GET` | `/api/card1/{sid}/audit` | PRE4: this family's heart / replace / remove / undo log (who, item, room, time) |
| `GET` | `/api/card1/{sid}/cards/{tab}` | CARD1: image-only cards of one InDesign sub-tab (no prices), this flat's spaces, and the family's ♥ state |
| `POST` | `/api/card1/{sid}/confirm` | PRE5 staff: freeze version N (choices + images + sources), its book and PDF — never altered later. Items 'Not chosen' → 409 with the list unless anyway=true. The TV / share token / signed-out can't call this |
| `POST` | `/api/card1/{sid}/heart` | CARD1: Save ♥ — one selection per chosen room (or Whole home); pattern / product rules replace with Undo |
| `GET` | `/api/card1/{sid}/heart-rooms` | IND2: the room picker of the one-tap ♥ — this flat's rooms (model / flat order) + the family's ♥ state |
| `GET` | `/api/card1/{sid}/hub` | PRE5: Choose items — every space of this VV flat in model order: Look, Pattern, categories (♥ / Default / Not chosen), Inspirational / WoA picks with source; Whole home on top; '<n> to choose'; latest version + 'Changed since'. Non-VV flats → {vv: false} |
| `GET` | `/api/card1/{sid}/inspirational` | PRE4: Inspirational — pool pictures + 'From other homes' as CARD1 cards by category; room / category filters; first 12 per row (group= returns one row in full). No family, flat code or price. |
| `GET` | `/api/card1/{sid}/inspo` | PRE3: Pattern → Specific for this flat — space chips (model order) with progress, one space's patterns + product rows |
| `GET` | `/api/card1/{sid}/selections` | CARD1: this family's selections for this flat (new + earlier hearts read as selections) |
| `POST` | `/api/card1/{sid}/undo` | CARD1: Undo within 10 s — restores the exact previous selection |
| `POST` | `/api/card1/{sid}/unheart` | CARD1: un-heart — removes only this item's selections (and its earlier heart) |
| `GET` | `/api/card1/{sid}/versions/{n}` | PRE5: a confirmed version's frozen book (its own family's staff only) |
| `GET` | `/api/card1/{sid}/versions/{n}/pdf` | PRE5: a confirmed version's PDF, byte-for-byte as made at Confirm |
| `GET` | `/api/card1/{sid}/woa` | PRE4: World of Aesthetics — its products and boards as CARD1 cards by category; room / category filters; lazy rows |
| `POST` | `/api/cards/move` | Move a board or picture card to another room / section (Owner, Designer). Label only; logged; 409 + used_in for a placed picture unless confirm |
| `GET` | `/api/cards/moves` | Recently moved (Owner): the last 100 moves, newest first, with Undo state; optional card filter |
| `POST` | `/api/cards/moves/{mid}/undo` | Undo a move: restores the previous room / section (Owner, Designer) |
| `POST` | `/api/cards/report` | Wrong room? Tell the studio — any signed-in staff; optional suggested room; queued for the Owner |
| `GET` | `/api/cards/reports` | Reported cards (Owner): open reports by default |
| `POST` | `/api/cards/reports/{rid}` | Owner closes a report: Move (applies the move, as /move) or Dismiss; records who and when |
| `GET` | `/api/cards/rooms` | Move to… choices: board rooms, picture room classes and item sections (with item counts) |
| `GET` | `/api/cards/used/{pid}` | Where a picture is used (boards, photo pools, fitted options) — shown before a move |
| `GET` | `/api/client/preview` | Client-facing list preview: placed, non-draft categories with designs approved for the theme |
| `GET` | `/api/customise/gaps` | PRES3 staff-only: categories with fewer than 30 options, most-used in meetings first |
| `GET` | `/api/design3/settings` | BOOK3: is the 'New design book' on (default ON since the Owner's approval; OFF = the classic book) |
| `PATCH` | `/api/design3/settings` | BOOK3 (Owner): turn the 'New design book' on / off — affects PDFs made from now on; older copies never change |
| `GET` | `/api/designs` | Designs per level: number, name, status (Draft / Live), hero + 6-picture card set, rooms covered and what is missing |
| `GET` | `/api/designs/analytics` | Owner report (ID3.22): views and hearts per design and per picture (Present + public website), last N days; DEMO data excluded unless include_demo |
| `GET` | `/api/designs/coverage` | Coverage report: Live designs per level with ≥6 room pictures, shared heroes, picture reuse |
| `POST` | `/api/designs/events` | ID3.22: record a design view or a picture view in Present / staff (counters only) |
| `PUT` | `/api/designs/pictures/{pid}/hotspots` | ID3.18: reserved hotspot positions on a picture (x / y 0–1, optional catalogue item); the editor comes in ID5 |
| `GET` | `/api/designs/{code}` | Staff design page: every room picture with credit, palette, materials, signature, anchor poster and price range per flat type |
| `GET` | `/api/drm1/candidates/{cid}/{variant}` | DRM1: a detected product's picture (thumb / card, crop applied) or its page image |
| `GET` | `/api/drm1/guess/category` | DRM1: free category preselection from a file name + caption (LIB1 taxonomy.of; no AI) |
| `POST` | `/api/drm1/studio/changes/undo` | DRM1 P14: undo one Studio change exactly |
| `GET` | `/api/drm1/studio/items` | DRM1 P14: Studio 'From meetings' — WoA products and Vibe Board boards that came from meeting uploads, newest first |
| `POST` | `/api/drm1/studio/items/{iid}` | DRM1 P14: change one meeting item in the library (category / room / title / hide) — returns an Undo id |
| `GET` | `/api/drm1/{sid}` | DRM1: this meeting's dream uploads, the rooms with their category chips (LIB1 room fit), all categories, styles and limits |
| `PATCH` | `/api/drm1/{sid}/candidates/{cid}` | DRM1 P10: fix a detected product's title / category / room, or untick it |
| `POST` | `/api/drm1/{sid}/candidates/{cid}/box` | DRM1 P10: drag to fix a product's box on its page (pdf2 power-up rules) — Undo keeps the old one |
| `POST` | `/api/drm1/{sid}/candidates/{cid}/box/undo` | DRM1 P10: Undo the last box change |
| `POST` | `/api/drm1/{sid}/undo` | DRM1: undo a removal within 10 s (the family's choice comes back exactly) |
| `POST` | `/api/drm1/{sid}/upload` | DRM1: one dream upload (multipart): kind product / vibe / pdf, caption (≤120, required), tags, room, category (product), style (vibe) → company library at once + this family's choice; PDFs go to the free reader (worker) |
| `POST` | `/api/drm1/{sid}/uploads/{upload_id}/add` | DRM1 P12: 'Add N products' — each into the company library (WoA, staff decision) and this family's room plan; once only |
| `POST` | `/api/drm1/{sid}/uploads/{upload_id}/ai` | DRM1 P11: Read with AI — only on tap, behind the pdf2 switch, stops before $0.50 (existing pipeline: Flash, then Opus below 60 %) |
| `GET` | `/api/drm1/{sid}/uploads/{upload_id}/pages` | DRM1 P16: the PDF's pages as pictures for the in-app viewer (no new tab) and the TV mirror |
| `POST` | `/api/drm1/{sid}/uploads/{upload_id}/remove` | DRM1: remove an upload from this family (its choice goes; a published library item stays) — Undo for 10 s |
| `GET` | `/api/drm1/{sid}/uploads/{upload_id}/review` | DRM1 P10: the PDF review sheet — page thumbnails with detected products (title, LIB1 category, room), Needs review, Read-with-AI estimate |
| `GET` | `/api/drm1/{sid}/uploads/{upload_id}/status` | DRM1: a PDF upload's reader progress (pages read / done / couldn't read) |
| `GET` | `/api/enquiries` | Enquiries inbox (Owner / Consultant / Front desk); phones masked to last 4 digits |
| `GET` | `/api/enquiries/{qid}` | Enquiry detail (full phone) |
| `PATCH` | `/api/enquiries/{qid}` | Set enquiry status New / Contacted / Closed |
| `GET` | `/api/estimates` | Staff: estimates list with revisions |
| `POST` | `/api/estimates` | Staff: save an estimate, optionally to a new or existing enquiry |
| `GET` | `/api/estimates/{eid}` | Staff: estimate with every revision |
| `PUT` | `/api/estimates/{eid}` | Staff: edit an estimate → new revision on the current rate book; earlier revisions kept |
| `POST` | `/api/estimates/{eid}/revoke` | Staff: revoke the private share link |
| `POST` | `/api/families` | New family (Consultant / Front desk / Owner / Designer); duplicate mobile → open existing |
| `GET` | `/api/families` | Families list: search, status chips, masked phones |
| `GET` | `/api/families-deleted` | Owner: recently deleted families (for undo) |
| `GET` | `/api/families/{fid}` | Family profile (Owner / Consultant / Front desk / Designer): members, flats with rooms, brief, private budget band, timeline |
| `PATCH` | `/api/families/{fid}` | Edit a family (status, members, brief, budget band, move-in, language, source, consent, linked estimate, archive) |
| `GET` | `/api/families/{fid}/catalogue` | PRES3 '+ Add': categories from every library, or items of one category / a search (e.g. 'fridge') — with fit for the room |
| `GET` | `/api/families/{fid}/colours` | Mood boards chapter: per room in scope a row of Poster Studio boards for the chosen level, and the room's palette |
| `POST` | `/api/families/{fid}/confirm` | Confirm: freeze Selection vN (SEL-2026-xxxxx-vN), store the PDF bytes, status Confirmed, timeline entry |
| `POST` | `/api/families/{fid}/custom-photo` | PRES3: photo for a custom item (JPG / PNG / WebP up to 15 MB) → private asset id |
| `GET` | `/api/families/{fid}/customise` | Customise chapter: chosen look's in-scope rooms with included / changed items, extras, favourites, per-room change counter, change log |
| `GET` | `/api/families/{fid}/customise/alternatives` | Compatible alternatives for a slot: approved for the category AND the look's level; 'Check fit' when wider than the wall; favourites first; search + colour / material filters |
| `GET` | `/api/families/{fid}/customise/options` | PRES3: a slot's options from every product source — 'Matches this design' first, then 'More from our library'; only options that fit the room (FIT1); level / colour / material filters + search |
| `POST` | `/api/families/{fid}/delete` | Owner: delete a family (soft — hidden everywhere, undo with /restore). Blocked once it has a confirmed Selection |
| `GET` | `/api/families/{fid}/favourites` | Family favourites grouped by room and by category |
| `POST` | `/api/families/{fid}/favourites/share` | Create an expiring (7 days) read-only favourites link — no prices, no internal fields |
| `DELETE` | `/api/families/{fid}/favourites/share/{token}` | Revoke a favourites link |
| `GET` | `/api/families/{fid}/fit` | Meeting 'Fits my rooms': Made for your flat (top 3 per level) + per room the fitted options with fit captions |
| `POST` | `/api/families/{fid}/flats` | Add another flat to the family |
| `PATCH` | `/api/families/{fid}/flats/{unit_id}` | Meeting edit: BHK / carpet area for THIS family's flat only (Master flat and flat type untouched) |
| `GET` | `/api/families/{fid}/indesign` | InDesign chapter: the 5 styles of a category for the family's own flat type, with tour (in-scope rooms, own sizes, retained), reactions, compare, staff notes, 'Why this style' |
| `GET` | `/api/families/{fid}/indesign/compare` | Compare 2–4 ticked designs side by side, room by room (ID3 REQ-697) |
| `GET` | `/api/families/{fid}/inspiration` | Meeting 'World of Aesthetics': inspiration labelled 'sized for your rooms by our designer' |
| `GET` | `/api/families/{fid}/moodboards` | Family's boards per in-scope room (Inherited = style anchor, Custom = assigned), mood words, history, compare set, sample list |
| `POST` | `/api/families/{fid}/notes` | Staff-only meeting note; saved to the family Timeline (never on the TV, the share page or a PDF) |
| `GET` | `/api/families/{fid}/posters` | InDesign 'Mood posters': every finished Poster Studio board by level and room, with the design it belongs to |
| `POST` | `/api/families/{fid}/present` | Start or resume Present mode for a family (resumes the last chapter) |
| `GET` | `/api/families/{fid}/price` | Engine price analysis of the effective selection (paise; range GST extra). Estimator / Owner get bands, confidence and source |
| `POST` | `/api/families/{fid}/price/narrative` | Short AI narrative of cost drivers and savings ideas from engine numbers only; validated; 20 s timeout → engine-only summary. Header X-VV-Force-AI-Failure: 1 = test hook |
| `GET` | `/api/families/{fid}/pricing` | PRES4 staff-only Pricing (Owner, Sales Manager, Consultant): price of the current selection incl. on/off, added and custom items, range, copy-ready message |
| `POST` | `/api/families/{fid}/restore` | Owner: undo a family delete |
| `GET` | `/api/families/{fid}/review` | Review chapter: flat, chosen style with pictures, favourites by room & category, boards with mood words, remarks, price analysis, versions |
| `PATCH` | `/api/families/{fid}/rooms` | Per-room scope (in / deferred / out), retained furniture and member → room |
| `PATCH` | `/api/families/{fid}/selection` | Change the family's selection (reactions, compare, notes, choose / undo, swaps, extras, favourites, notes, undo last, apply to rooms). Never mutates the InDesign look. |
| `GET` | `/api/families/{fid}/selections/{ref}/pdf` | Frozen Selection PDF — the stored bytes (identical hash on every reopen) |
| `POST` | `/api/families/{fid}/selections/{ref}/share` | Expiring (7 days) link to the frozen PDF + WhatsApp share text in the test outbox (nothing is sent) |
| `POST` | `/api/families/{fid}/shares` | Create a private 7-day share link of the family's loved designs and hearted pictures (no prices); the token is shown once |
| `GET` | `/api/families/{fid}/shares` | Share links for this family (active, expired, revoked) |
| `POST` | `/api/families/{fid}/shares/{sid}/revoke` | Revoke a share link at once |
| `GET` | `/api/families/{fid}/your-flat` | Your flat: home films per level (only levels that exist) and plans (only when uploaded) |
| `POST` | `/api/films` | Owner / Designer: add a film by YouTube link (oEmbed title + thumbnail, no API key) |
| `GET` | `/api/films` | Films library (filter by tag, featured, archived) |
| `PATCH` | `/api/films/links/{lid}` | Owner / Designer: change a link's level |
| `DELETE` | `/api/films/links/{lid}` | Owner / Designer: remove a link (flats stop getting the film at once) |
| `POST` | `/api/films/upload` | Owner / Designer: upload a video to the studio channel (resumable, Unlisted, embeddable) and add it to the library |
| `GET` | `/api/films/youtube/connect` | Owner: start Google OAuth for YouTube upload |
| `GET` | `/api/films/youtube/status` | Is YouTube upload configured / connected? |
| `PATCH` | `/api/films/{fid}` | Owner / Designer: tags, featured, welcome film (only one), archive |
| `GET` | `/api/films/{fid}/links` | Owner / Designer: where a film plays (projects, towers, flat types, single flats) with its level, and 'Plays for N flats' |
| `POST` | `/api/films/{fid}/links` | Owner / Designer: link a film to a project / tower / flat type / single flat at one level (Minimal, Modern, Luxe or General) |
| `POST` | `/api/films/{fid}/play` | Count a play (when the iframe is opened) |
| `GET` | `/api/fit/layouts` | Designer / Owner: every flat type with its fitted-options status |
| `GET` | `/api/fit/layouts/{lid}` | Designer / Owner: rooms → categories → 10 fitted options with sketch, fit spec, picture source and render kit |
| `POST` | `/api/fit/layouts/{lid}/rebuild` | Designer / Owner: rebuild this flat type's fitted options in the background (free) |
| `POST` | `/api/fit/options/{oid}/drop` | Designer / Owner: drop pictures into an empty option (PNG / JPG / WebP / ZIP / PDF) → VV originals, carded locally; the judge waits (no paid AI) |
| `GET` | `/api/fit/options/{oid}/quantities` | SPACE1: private quantity basis per item (rft / sqft / nos) — Owner / Consultant only; never on the meeting, TV or PDF; no prices |
| `GET` | `/api/fit/sketch/{oid}.png` | To-scale top-view sketch of one fitted option (no prices; used by the meeting, the TV and the designer page) |
| `GET` | `/api/fit/vv/{pid}.jpg` | A judge-passed VV visualisation (only passing pictures are ever served) |
| `GET` | `/api/flat-type-library` | MAS1: every flat type, independent of projects — search name / code / BHK / area; first used in; used by N flats in M projects |
| `POST` | `/api/flat-type-library` | MAS1: create a flat type in the library — no project needed |
| `GET` | `/api/flat-type-library/{lid}` | MAS1: flat type with rooms, plan, first used in and the flats / projects using it |
| `POST` | `/api/flat-type-library/{lid}/duplicate` | MAS1: 'Duplicate as new type' — rooms, sizes and 2D plan copied under a new name; original untouched |
| `PATCH` | `/api/flat-type-library/{lid}/rooms` | MAS1: edit room sizes — first returns 'This changes N flats in M projects'; confirm saves a NEW plan revision (flats stay pinned) |
| `GET` | `/api/flat-types/{fid}` | Flat type: society, BHK, areas, rooms (area type + size), flat count, blocks and its three looks |
| `GET` | `/api/flat-types/{fid}/compare` | Compare one area across the 5 styles of a category for a flat type |
| `POST` | `/api/flat-types/{fid}/looks` | Create all 15 InDesign looks (5 styles × Minimal / Modern / Luxe) as drafts from room recipes, sized from room dimensions; existing looks skipped |
| `GET` | `/api/flat-types/{fid}/readiness` | InDesign readiness for one flat type: per style status, reasons, and same-category duplicate hero products |
| `PATCH` | `/api/floors/{fid}` | MAS1: rename a floor (e.g. 'G' → 'Ground') |
| `GET` | `/api/floors/{fid}/units` | Units on a floor (numbers are text: '0502' keeps its zero) |
| `GET` | `/api/fm1/analytics` | Opens and minutes watched per walkthrough and video |
| `GET` | `/api/fm1/broken` | Broken links: walkthroughs and films that failed the daily check |
| `POST` | `/api/fm1/broken/check` | Run the link check now |
| `GET` | `/api/fm1/library` | All videos (PRES1 films) and walkthroughs / 360 tours with provider, cover, embed result, health and 'Plays for N flats' |
| `POST` | `/api/fm1/media/{media}/{mid}/open` | Count an open (player shown) |
| `POST` | `/api/fm1/media/{media}/{mid}/watch` | Add watched seconds (the player reports every 30 s while visible) |
| `GET` | `/api/fm1/panel/{kind}/{tid}` | Films & walkthroughs panel: every library item with a tick per level (Minimal / Modern / Luxe / General) at this target |
| `POST` | `/api/fm1/panel/{kind}/{tid}/paste` | Paste a new link here: adds it to the library (film for YouTube, walkthrough otherwise) and links it in one step |
| `POST` | `/api/fm1/panel/{kind}/{tid}/toggle` | Tick / untick one item at one level here (flats get it or lose it at once) |
| `POST` | `/api/fm1/tours` | Add a walkthrough / 360 tour / video by any https link: provider detected, title + cover filled, embed check run |
| `PATCH` | `/api/fm1/tours/{tid}` | Title, type, per-room links (e.g. Living → ?room=1) or archive |
| `POST` | `/api/fm1/tours/{tid}/check` | Re-check one link now (plays inside VV? still reachable?) |
| `GET` | `/api/fm1/tours/{tid}/files/{fid}` | Download a tour file (our stored copy) as an attachment — the meeting stays where it is |
| `POST` | `/api/fm1/tours/{tid}/files/{fid}/use-as-plan` | Use a tour file as a flat type's 2D plan (replaces today's; the old one stays in the plan history) |
| `GET` | `/api/free/models` | 16 CC0 3D models (files not supplied) |
| `GET` | `/api/free/refs` | Free starter library: room references (kind=room) or swatches (kind=swatch) |
| `GET` | `/api/free/refs/{code}` | One free reference |
| `GET` | `/api/hj/categories` | HJ1: the Home Jewels categories with counts by status |
| `GET` | `/api/hj/items` | HJ1: review queue (ready / approved / held / rejected) by category |
| `POST` | `/api/hj/items/review` | HJ1: Owner approves; Owner or Designer holds or rejects (bulk, with Undo) |
| `GET` | `/api/hj/run` | HJ1: the latest run report (candidates, rejects by reason, ready per category, spend) |
| `POST` | `/api/hj/run` | HJ1 (Owner): collect Home Jewels — turns the `hj` AI switch on for the run and OFF after |
| `POST` | `/api/hj/undo/{uid}` | HJ1: undo one review action |
| `GET` | `/api/hj2/bundle` | Status |
| `POST` | `/api/hj2/bundle/export` | Export |
| `POST` | `/api/hj2/bundle/import` | Import  |
| `POST` | `/api/hj2/bundle/revert/{batch}` | Revert |
| `GET` | `/api/hj2/coverage` | HJ2: room × category counts (ready + approved) with a gap report |
| `GET` | `/api/hj2/dupes` | HJ2: near-duplicate pairs (pHash ≤ 10) among ready + approved, minus pairs marked Keep |
| `POST` | `/api/hj2/dupes/keep` | HJ2: keep both pictures of a near-duplicate pair (hides the pair) |
| `GET` | `/api/hj2/export.csv` | HJ2 (Owner): every item with tags, title, licence, credit and source URL |
| `GET` | `/api/hj2/items` | HJ2: queue with filters + facets (status, category, room, style, material, placement, size, colour, Check tags, CTO-approved) |
| `GET` | `/api/hj2/items/{iid}` | HJ2: one item with its history and up to 8 similar items (tags + colour) |
| `POST` | `/api/hj2/review` | HJ2: Owner approves / un-approves; Owner or Designer holds / rejects — singly or in bulk, with Undo and audit |
| `GET` | `/api/hj2/summary` | HJ2: counts, CTO banner, Check tags count, spend and the hj switch |
| `POST` | `/api/hj2/tags` | HJ2: Owner or Designer edits tags (single or bulk) from the vocabularies, with audit and Undo |
| `POST` | `/api/hj2/undo/{uid}` | HJ2: undo one review or tag edit |
| `GET` | `/api/hj3/settings` | HJ3: the Owner settings (Home Jewels chapter, Room complete moment) + whether the chapter shows |
| `PUT` | `/api/hj3/settings` | HJ3 (Owner): turn the chapter / the Room complete moment on or off (hearts are never deleted) |
| `GET` | `/api/hj3/{sid}/store` | HJ3: Home Jewels for one room of this meeting's flat (approved only, no prices): hero, aisles, 'Goes with your pattern', hearts |
| `POST` | `/api/hj4/batches/{bid}/restore` | HJ4: Restore an undone upload — each jewel gets back the status it had |
| `POST` | `/api/hj4/batches/{bid}/undo` | HJ4: Undo this upload — the batch's jewels are hidden as rejected (reason 'undone'); files are kept |
| `GET` | `/api/hj4/candidates/{cid}/thumb` | HJ4: a found picture of a Home Jewels PDF |
| `POST` | `/api/hj4/check` | HJ4: free pre-check of one picture before saving — quality, exact / near duplicate, guessed category, title and palette (nothing is stored) |
| `PATCH` | `/api/hj4/items/{iid}` | HJ4: edit an uploaded jewel's category, tags or title (the meeting chapter follows straight away) |
| `POST` | `/api/hj4/pdfs` | HJ4: upload a catalogue PDF — the shared PDF reader (text, OCR for scanned pages, collage split) runs as a background job |
| `GET` | `/api/hj4/pdfs/{jid}` | HJ4: a PDF's reader progress, then its review grid — each found picture with a suggested category, title and a tick |
| `POST` | `/api/hj4/pdfs/{jid}/add` | HJ4: 'Add N to Home Jewels' — the ticked pictures with their chosen category and tags (each once; quality + duplicate rules as for pictures) |
| `POST` | `/api/hj4/pdfs/{jid}/ai` | HJ4: Read with AI — only on tap, behind the pdf2 switch, stops before $0.50 for this PDF (the existing Flash → Opus pipeline) |
| `POST` | `/api/hj4/pdfs/{jid}/retry` | HJ4: run a PDF that couldn't be read again |
| `POST` | `/api/hj4/pictures` | HJ4: save one uploaded picture as a Home Jewel (category required; tags from the HJ lists; exact duplicates skipped, near ones need keep_near) |
| `GET` | `/api/hj4/settings` | HJ4: is the Owner switch 'Home Jewels upload' on (Owner / Designer) |
| `PUT` | `/api/hj4/settings` | HJ4 (Owner): turn 'Home Jewels upload' on or off — off hides the Upload tab and refuses its writes; nothing is deleted |
| `GET` | `/api/hj4/uploads` | HJ4: My uploads — uploaded jewels (search by title, brand or category) and the upload batches with Undo / Restore |
| `GET` | `/api/hj5/pinterest` | HJ5 (Owner): the 'From Pinterest' card — VV boards (cached), category mapping, last run, the 'Show Pinterest jewels' switch |
| `POST` | `/api/hj5/pinterest/bring` | HJ5 (Owner): Bring into review — new pins through the free gates and the premium AI check (HJ5 cap) into the review sheets. Nothing is approved |
| `POST` | `/api/hj5/pinterest/check` | HJ5 (Owner): Check boards — dry run (new pins, duplicates, too small). Read-only, no AI, no writes |
| `PUT` | `/api/hj5/pinterest/map` | HJ5 (Owner): map a board to a Home Jewels category |
| `GET` | `/api/hj5/pinterest/runs/{run_id}` | HJ5 (Owner): one Pinterest run |
| `PUT` | `/api/hj5/pinterest/show` | HJ5 (Owner): 'Show Pinterest jewels' — off hides every Pinterest jewel from meetings at once; nothing is deleted |
| `GET` | `/api/hrt1/{sid}/heart` | HRT1: Heart — every heart of this family's flat, room by room (model / layout order) then Whole home; VV rooms add Pattern / product Default · Not chosen and '<m> to choose'. Older families: layout rooms, hearts only. No prices. |
| `POST` | `/api/hrt1/{sid}/move` | HRT1: move one native heart to another room (or Whole home) with Undo; CARD1 rules — 409 'Replace <old> in <room>?' unless replace |
| `POST` | `/api/hrt1/{sid}/remove` | HRT1: remove one native heart (this exact row) — 10 s Undo via /card1/{sid}/undo. Earlier picks are read-only |
| `POST` | `/api/hrt1/{sid}/undo` | HRT1: Undo a Heart remove / move within 10 s — restores exactly the rows it changed |
| `GET` | `/api/ideas` | My ideas (current staff member) |
| `POST` | `/api/ideas` | Save an idea note on a free reference |
| `DELETE` | `/api/ideas/{idea_id}` | Remove one of my ideas |
| `GET` | `/api/indesign-styles` | InDesign styles: 5 per category (Minimal, Modern, Luxe) with name, story, anchor mood board and palette |
| `PATCH` | `/api/indesign-styles/{sid}` | Owner: rename a style, edit its 2-line story or change its anchor mood board (never a Garden-greens board) |
| `GET` | `/api/insp2/families/{fid}/hearts` | INSP2: this family's hearted inspiration keys (kind:id, e.g. specific:sp-…) and the selection version a heart must send |
| `GET` | `/api/insp6/settings` | INSP6: 'False ceiling swap' (default ON) — Inspirational ↔ World of Aesthetics False ceiling in the meeting's Inspiration chapter |
| `PATCH` | `/api/insp6/settings` | INSP6 (Owner): turn 'False ceiling swap' on or off — a display rule only, no record moves |
| `GET` | `/api/inspiration/boards` | INSP1 Room boards gallery: approved library boards (credited poster, thumbnail + large URLs) with room / style / level / colour / search filters, counts per filter value (given the other filters), sort room_style · newest · loved, paged. Staff only; no prices. |
| `GET` | `/api/inspiration/boards/{code}` | INSP1 one gallery board (full-screen viewer): poster URLs, style, room, level, palette, story, credits. 404 if not approved. |
| `GET` | `/api/inspiration/present/{fid}` | INSP1 Present: the gallery's starting filter for this family — its rooms (board room names) and its chosen design's level / style |
| `GET` | `/api/layout-grid` | Flat type × theme grid of one society (Aranya: 25 × 3 = 75 cells) with room coverage and next action |
| `GET` | `/api/layouts` | Flat types (layouts) of one society grouped by BHK; default = the first society |
| `GET` | `/api/layouts/{key}` | Layout with a revision: plan source/orientation, rooms, walls, measurements, coverage |
| `GET` | `/api/layouts/{key}/readiness` | Readiness per room for all three themes |
| `POST` | `/api/layouts/{key}/revisions` | New plan revision (optionally an uploaded plan image); copies rooms with their IDs |
| `POST` | `/api/layouts/{key}/revisions/{rev}/measurements` | Add a measurement (always saved as Estimated) |
| `POST` | `/api/layouts/{key}/revisions/{rev}/measurements/{mid}/confirm` | Confirm as measured (explicit action, records who) |
| `PATCH` | `/api/layouts/{key}/revisions/{rev}/rooms/{room_id}` | Rename a room for the household, place its pin/outline (0–1 plan coordinates) |
| `PUT` | `/api/layouts/{key}/revisions/{rev}/tour` | Reorder the room tour (drawing coordinates unchanged) |
| `POST` | `/api/layouts/{key}/revisions/{rev}/walls` | Create a physical wall shared by one or two rooms |
| `POST` | `/api/layouts/{key}/revisions/{rev}/walls/{wid}/variances` | Record a site difference on a wall |
| `POST` | `/api/layouts/{key}/variants` | Create a project-specific layout variant (parent unchanged) |
| `GET` | `/api/library/boards` | Mood boards; optional collection filter |
| `GET` | `/api/library/checklist` | Planning checklist (14 groups / 50 questions) |
| `GET` | `/api/library/families` | Family navigator with item counts |
| `GET` | `/api/library/guides` | Room guides with linked proposed families |
| `GET` | `/api/library/items` | Library grid (paged); filters: family, theme, room, q |
| `GET` | `/api/library/proposed-families` | 72 proposed families |
| `GET` | `/api/library/rooms` | Source rooms with counts |
| `GET` | `/api/live1/missing` | Studio → Missing pictures (Owner, Designer): one row per asset, where it was seen, last seen |
| `POST` | `/api/live1/missing` | Report a picture that failed to load (de-duplicated per asset; ignored when the file actually reads) |
| `GET` | `/api/live1/missing/count` | Studio home banner count (Owner, Designer) |
| `POST` | `/api/live1/missing/{asset_id}/gone` | Mark as gone: leaves the list, staff tiles show 'Picture removed'; nothing is deleted |
| `POST` | `/api/live1/reupload/undo/{uid}` | Undo a re-upload: the asset points at its previous files again (same id) |
| `POST` | `/api/live1/reupload/{asset_id}` | Re-upload: new file for the SAME asset (id + source_key kept), variants regenerated, missing mark cleared; Undo-able |
| `GET` | `/api/live1/setup` | Owner: Live setup steps, each from real state (+ whether to auto-show it for this build) |
| `POST` | `/api/live1/setup/dismiss` | Owner: keep Live setup closed until the next deploy |
| `POST` | `/api/live1/setup/looked` | Owner: the one manual tick — looked at the new parts (for this build) |
| `GET` | `/api/looks/{pid}/film` | Look film manifest (no prices): title card, one shot per room with size caption, palette card, end card + MP4 status |
| `GET` | `/api/looks/{pid}/film/mp4` | Download the cached MP4 for the current revision (409 while it is being prepared) |
| `POST` | `/api/looks/{pid}/film/render` | Render the MP4 for the current revision (background job; reused once ready) |
| `PATCH` | `/api/looks/{pid}/studio-film` | Owner / Designer: attach (or detach with null) a Films-library YouTube film as this look's Studio film |
| `GET` | `/api/media/{asset_id}/{variant}` | Private image derivative (session cookie required); ?w=480/960 → a right-sized card image, cached once |
| `GET` | `/api/meet3/families/{fid}/confirmed` | MEET3: the family's confirmed selections (meeting versions + Selection reviews) with their PDF state |
| `POST` | `/api/meet3/families/{fid}/versions/{vid}/pdf` | MEET3 (Owner, Consultant, Designer): Create / Make again the PDF of a confirmed version — background job |
| `GET` | `/api/meet3/families/{fid}/versions/{vid}/pdf/{rev}` | MEET3: download one PDF revision (in-app; rev 1 of an old version = its original bytes) |
| `GET` | `/api/meet3/settings` | MEET3: is 'PDF in meeting' on (default OFF) |
| `PATCH` | `/api/meet3/settings` | MEET3 (Owner): turn 'PDF in meeting' on / off |
| `GET` | `/api/meet3/to-make` | MEET3: families with a confirmed version still waiting for its PDF (Families list chip) |
| `GET` | `/api/meetings/find` | Start meeting: find a family (name / phone / ref) or a flat (label) from our records |
| `GET` | `/api/meetings/projects` | Start meeting: projects → towers → flats |
| `GET` | `/api/meetings/projects/{sid}/flat-types` | Flat types of a project (film links) |
| `GET` | `/api/meetings/projects/{sid}/towers` | Start meeting: towers of a project |
| `POST` | `/api/meetings/start` | Start a meeting: a family / flat from our records, or a guest meeting with nothing required (Home / Office) |
| `GET` | `/api/meetings/towers/{tid}/flats` | Start meeting: flats of a tower |
| `GET` | `/api/moodboards` | Mood-board gallery: category (level) and colour-collection filters; hidden boards excluded |
| `POST` | `/api/moodboards` | Designer adds a board |
| `GET` | `/api/moodboards/{code}` | One board: 5 colour roles with name + hex, material direction, swatches, products in these tones, suitable rooms |
| `PATCH` | `/api/moodboards/{code}` | Designer approves a board per category or hides it (kept on selections already using it) |
| `GET` | `/api/note1/{sid}` | NOTE1: this meeting's rooms (room-plan order) + Whole home with their numbered notes, and the numbered Remarks |
| `POST` | `/api/note1/{sid}/undo` | NOTE1: undo a save within 10 s (restores exactly what was there before) |
| `PUT` | `/api/note1/{sid}/{key}` | NOTE1: save one room's notes (key = room id / whole) or the Remarks (key = remarks); 10 s Undo |
| `GET` | `/api/note2/families/{fid}` | NOTE2: the family's live step + item notes per flat (profile Overview); staff only |
| `GET` | `/api/note2/{sid}` | NOTE2: this meeting's step notes + item notes in one call (the UI loads it once per meeting) |
| `PUT` | `/api/note2/{sid}/item` | NOTE2: the note on one hearted / selected item (≤500 characters); empty → removed; 10 s Undo |
| `PUT` | `/api/note2/{sid}/step` | NOTE2: save one step's points for a room (or Whole home); ≤30 points, ≤500 characters each; empty → removed; 10 s Undo |
| `POST` | `/api/note2/{sid}/undo` | NOTE2: undo a save within 10 s (restores exactly what was there before) |
| `GET` | `/api/outbox` | In-app test outbox (outbound email/SMS disabled) |
| `POST` | `/api/package-revs/{rid}/activate` | Publisher / Owner: activate a draft (immutable; blocked while required slots lack defaults) |
| `POST` | `/api/package-revs/{rid}/copy-to` | Copy room structure to another theme's draft; options not approved for that theme are not copied |
| `GET` | `/api/package-revs/{rid}/preview` | Zero-click preview: every room's included default for an example unit |
| `PATCH` | `/api/package-revs/{rid}/rooms/{room_id}` | Room canvas: scene image, comparison angles, hotspots (each needs a text label), rationale |
| `POST` | `/api/package-revs/{rid}/rooms/{room_id}/slots` | Add or replace a room slot (category, included default, count + unit, compatibility, components) |
| `DELETE` | `/api/package-revs/{rid}/rooms/{room_id}/slots/{slot_id}` | Remove a slot from a draft |
| `GET` | `/api/package-revs/{rid}/rooms/{room_id}/slots/{slot_id}/eligible` | Compatible replacements (theme-approved, width / hand / material) with counts |
| `GET` | `/api/packages` | Packages / looks (one per flat type × category × InDesign style); style 1 first |
| `POST` | `/api/packages` | Create the package for a layout × theme (refused if one exists) |
| `GET` | `/api/packages/{pid}` | Package with revisions and the working revision (draft, else active) enriched |
| `GET` | `/api/packages/{pid}/compare` | Compare two revisions: changed defaults and media highlighted |
| `GET` | `/api/packages/{pid}/indicative-price` | Indicative price of a look: every priced line (qty from room size × rate-book rate) through the calculator engine |
| `POST` | `/api/packages/{pid}/revisions` | Start a new draft revision from the active one |
| `GET` | `/api/paid-ai` | Owner: which paid-AI features are switched on (paused ones default off; price narrative defaults on) |
| `PATCH` | `/api/paid-ai` | Owner: switch paid-AI features on or off, e.g. {"growth": true} |
| `GET` | `/api/paid-ai/overview` | FIX1: Owner — every paid AI feature: switch, cap, spend this month and the last 20 calls |
| `GET` | `/api/people` | List staff (owner only) |
| `POST` | `/api/people` | Add an employee (owner only) |
| `POST` | `/api/people/{person_id}/reset-password` | Owner: set a new temporary password (shown once); ends their sessions |
| `POST` | `/api/people/{person_id}/restore` | MAS1 Owner: give a revoked person access again (Recently deleted → Restore); they sign in with their old password |
| `POST` | `/api/people/{person_id}/revoke` | Revoke an employee (owner only) |
| `POST` | `/api/people/{person_id}/sales-manager` | Owner: make a Consultant a Sales Manager (or back) |
| `GET` | `/api/pictures` | Curation queue / library: filter by status, room, style, source, confidence |
| `POST` | `/api/pictures/ai-lane/render` | AI render lane (stub): Owner switch + budget cap; makes zero AI calls in ID1 |
| `POST` | `/api/pictures/batch` | Run a sourcing batch (style × room, capped) — preview curation server only (local OpenCLIP) |
| `POST` | `/api/pictures/decide` | Approve / reject / change room class / tag style / set angle — one or many (keyboard queue + bulk) |
| `GET` | `/api/pictures/jobs/{job_id}` | Sourcing job / batch progress |
| `POST` | `/api/pictures/jobs/{job_id}/stop` | Stop a sourcing job at the next step (resumable) |
| `GET` | `/api/pictures/models` | OPS1 REQ-705: are the local picture models (separate curation env) installed on this server? |
| `POST` | `/api/pictures/preapprove/apply` | Owner: Auto-approval v2 over classified candidates (optionally one batch) — all of model A, model B, search room and metadata must agree; others become Unsure |
| `GET` | `/api/pictures/settings` | Picture settings (pre-approval, thresholds, AI render lane) |
| `PATCH` | `/api/pictures/settings` | Owner: Studio pre-approval switch + thresholds, coverage target, AI render lane switch + budget cap |
| `GET` | `/api/pictures/stats` | Coverage dashboard: room class × style (approved / candidates / needed), totals by provider and status, provider usage vs limits |
| `GET` | `/api/pictures/taxonomy` | Room classes (mapped from the 20 area types), styles, levels, licences |
| `POST` | `/api/pictures/upload` | Owner / Designer: bulk-upload VV project photos and renders tagged by room, design, society/flat and consent — ranked first |
| `GET` | `/api/pictures/vault` | Private inspiration vault — staff only, never public, never in PDFs |
| `POST` | `/api/pictures/vault` | Save any link (Google Images, Livspace, Pinterest, anywhere) as a private reference — nothing is downloaded |
| `DELETE` | `/api/pictures/vault/{vid}` | Archive a vault reference (never hard-deleted) |
| `POST` | `/api/pictures/vault/{vid}/import` | Verify licence & import — only with licence evidence from the source page (CC0 / PDM / CC BY / CC BY-SA / written permission); Pinterest never |
| `GET` | `/api/pictures/{pid}` | One picture with credit + licence (viewer) |
| `POST` | `/api/pictures/{pid}/report` | Staff safety net: 'Wrong picture' — hides it everywhere (back to the queue, never shown) and counts on the dashboard |
| `POST` | `/api/plans` | Upload a 2D plan (JPG / PNG / WebP / PDF) or a 3D view (JPG / PNG / WebP) on a flat type, a single flat or a family's flat — private files |
| `GET` | `/api/plans` | Plans uploaded on a flat type, flat or family |
| `GET` | `/api/plans/history` | Plan history of a flat type or single flat: every 2D plan and 3D view with date + who added / replaced / removed it |
| `DELETE` | `/api/plans/{pid}` | Remove a plan file |
| `GET` | `/api/plans/{pid}/pdf` | The original PDF of a 2D plan (signed-in staff only) |
| `POST` | `/api/plans/{pid}/restore` | Restore a replaced or removed plan (a 2D plan replaces today's one, which moves into the history) |
| `GET` | `/api/pool/flats/{fid}` | POOL1: a flat's Inspirational pool — every approved VV asset not in its Specific list, family rooms first, then style + level; Category / Room / Style / Level / Source filters with counts, search, paging; views all · boards · pictures. Family labels only; staff meta separate. No prices. |
| `GET` | `/api/pool/unused` | POOL1 Studio → Unused pictures: approved stored pictures on no board, no design slot and no Specific item — with category and room |
| `POST` | `/api/pool/unused/{pid}/place` | POOL1 'Add to a place…': make this unused picture a Specific item on a project / tower / flat (it then leaves the Unused list) |
| `GET` | `/api/present/{sid}` | Read a presentation (to resume it, or to see that it has ended) |
| `PATCH` | `/api/present/{sid}` | Move to a chapter / toggle Show prices / phone-only (TV follows) |
| `POST` | `/api/present/{sid}/end` | End the meeting: duration + chapters to the family timeline; TV unpaired |
| `POST` | `/api/present/{sid}/film` | Tablet → TV: film play / pause / position (TV mirrors within 1.5 s); package_id null closes the film |
| `POST` | `/api/present/{sid}/link-flat` | Inside a running meeting: bring the flat from our records — linked to this family, every choice kept (REQ-743) |
| `POST` | `/api/present/{sid}/tv` | Show on TV: a 6-digit code valid for 10 minutes |
| `POST` | `/api/present/{sid}/tv/end` | End the TV session (TV returns to the pairing screen) |
| `GET` | `/api/present2/{sid}/gallery` | GAL1/GAL2: Your home player — this flat's imported photos in order (room label, space for ♥), the flat's spaces and ♥ chips; none → the model imports itself (import.state) |
| `GET` | `/api/present2/{sid}/home` | PRE1: Your home — only this flat: code, tower, floor, flat type, spaces (ft-in + m), plans, and its walkthrough on Gallery |
| `GET` | `/api/present2/{sid}/plans` | GAL1: Your home inline plans — 2D pages (rendered, cached) and 3D (GLB orbit viewer or images), for this meeting's flat |
| `POST` | `/api/present2/{sid}/plans/3d-poster` | SEL1: the GLB 3D plan's poster (model-viewer toBlob, sent the first time staff open the 3D viewer) — stored once per model for the book |
| `GET` | `/api/present2/{sid}/plans/3d.glb` | GAL1: the meeting flat's 3D model (GLB / GLTF) for the inline orbit viewer — meeting staff, no Studio rights needed |
| `GET` | `/api/present2/{sid}/welcome` | PRE1: Welcome — project + tower names and the flat's resolved walkthrough (Auto walk); none → VV Experience Centre; else the welcome film |
| `GET` | `/api/projects` | Projects |
| `POST` | `/api/projects` | Create a project for a unit + theme (pins layout revision and active package revision) |
| `GET` | `/api/projects/{pid}` | Project with effective choice per slot (Included / Replaced / Omitted / Retained / Out of scope) |
| `POST` | `/api/projects/{pid}/digest` | Freeze a review digest (stored canonical JSON + sha256) |
| `GET` | `/api/projects/{pid}/digests/{did}` | Read a frozen digest (identical bytes + hash every time) |
| `GET` | `/api/projects/{pid}/estimator-lines` | Estimator lines for supplied pieces + per-slot status counts |
| `POST` | `/api/projects/{pid}/flags/clear` | Mark mapping-change flags reviewed |
| `POST` | `/api/projects/{pid}/overrides` | Replace (compatible only) / omit / retain / reset one line; before/after logged |
| `GET` | `/api/projects/{pid}/retained` | Retained (client-owned) pieces — zero new supply |
| `POST` | `/api/projects/{pid}/scope` | Mark a room in or out of scope |
| `POST` | `/api/projects/{pid}/upgrade` | Upgrade to a later package revision: lists conflicts; apply only when every conflict is confirmed |
| `POST` | `/api/public/calc` | Price a calculator flow on the published rate book (three levels) |
| `GET` | `/api/public/designs/picture/{pid}/{variant}` | Stored copy of a picture used by a Live design (assets stay Private; this route is the rights gate, ID1 Q-434) |
| `GET` | `/api/public/designs/{code}` | Public design page (ID3 REQ-700): Live designs only — number, name, story, palette, materials and every room picture with credit |
| `POST` | `/api/public/designs/{code}/view` | ID3.22: count a public design page view (no picture) or one picture shown in its viewer — Live designs only |
| `POST` | `/api/public/enquiries` | Book a free consultation (10-digit Indian mobile; same phone within 10 min kept as one enquiry) |
| `POST` | `/api/public/enquiry` | Public website enquiry → staff enquiry inbox (source 'website'); 10/min per IP; honeypot silently dropped; nothing is sent |
| `POST` | `/api/public/estimates` | Save an estimate → reference EST-YYYY-NNNNNN + private share token |
| `GET` | `/api/public/estimates/{token}` | Open a shared estimate (stored inputs, rate-book version and totals; never re-priced) |
| `GET` | `/api/public/estimates/{token}/pdf` | Branded A4 PDF of a shared estimate |
| `POST` | `/api/public/estimates/{token}/send` | 'Send me this estimate' → written to the in-app test outbox only |
| `GET` | `/api/public/favourites/{token}` | Public read-only favourites list (titles, category, room; images only when Public with rights) |
| `GET` | `/api/public/flat-lookup` | Public: find my flat (society slug + tower + flat number); 404 lists up to 3 nearest numbers; 10/min per IP |
| `GET` | `/api/public/flats/{sl}/{tower}/{number}` | Public flat page: flat type, carpet area, rooms with sizes, Minimal / Modern / Luxe looks with films; 30/min per IP |
| `GET` | `/api/public/health` | Public health: API + database |
| `GET` | `/api/public/hub` | Calculator hub cards with one public-safe image each |
| `GET` | `/api/public/img/{asset_id}/{variant}` | WEB2 public image: site imagery only (signed-in staff also get Public-eligible images); otherwise 404 |
| `GET` | `/api/public/inspiration/{key}` | Public inspiration board page (/inspiration/<slug>): collage, palette, materials, rooms — Public-eligible images only |
| `GET` | `/api/public/looks/{package_id}/gallery` | Public look gallery, room by room (only for looks of societies shown on the website; Public-eligible images only) |
| `GET` | `/api/public/looks/{pid}/film` | Public look film (only looks of societies shown on the website; private images replaced by the look's editorial board imagery) |
| `GET` | `/api/public/media/{asset_id}/{variant}` | Public-safe image: only audience Public with confirmed rights (Own photo / CC0 / Licensed) |
| `GET` | `/api/public/og` | HTML with Open Graph tags for link-preview crawlers (served for bot user agents) |
| `POST` | `/api/public/pageview` | Privacy-friendly page view: daily count per path; no cookies, no IP stored |
| `GET` | `/api/public/rates` | Published rate book (public, no sign-in). Money in paise |
| `GET` | `/api/public/robots.txt` | robots.txt: public site crawlable, staff paths disallowed |
| `GET` | `/api/public/selection/{token}` | Public, expiring link to a frozen Selection PDF |
| `GET` | `/api/public/seo` | SEO title, description and Open Graph image (Public-eligible) for a public path |
| `GET` | `/api/public/share/{token}` | Public share page data: loved designs and hearted pictures for one flat. No prices, no staff names, no quantities. 410 once expired or revoked |
| `GET` | `/api/public/share/{token}/book` | BOOK1: the read-only book 'Your beautiful home as imagined' for this share link. No prices, no staff names. 410 once expired or revoked |
| `GET` | `/api/public/share/{token}/media/{asset_id}` | An image on that share page (or its book; variant=large for the book) only, only while the link is live |
| `GET` | `/api/public/site` | WEB2 public: brand + contact (from the brand kit; empty lines left out), content blocks (en / hi), site-only imagery, calculators |
| `GET` | `/api/public/site-image/{tag}/{variant}` | WEB2: a site image by its tag (stable URL, so the home page can preload its hero) |
| `GET` | `/api/public/sitemap.xml` | Public sitemap: open pages only (home, process, why VV, visit, calculators, privacy, terms) |
| `GET` | `/api/public/societies` | Public: societies shown on the website (Owner toggle 'Show on website') |
| `GET` | `/api/public/societies/{sl}` | Public society page: towers, flat types and their Minimal / Modern / Luxe looks |
| `POST` | `/api/public/tv/claim` | Public: the TV enters the 6-digit code → read-only token scoped to that presentation |
| `GET` | `/api/public/tv/media/{asset_id}/{variant}` | Image for the paired TV: only assets on the TV's current screen, only with a live TV token |
| `GET` | `/api/public/tv/plan3d` | GAL1: the 3D model for the paired TV's Your home (live TV token only) |
| `GET` | `/api/public/tv/state` | Public, read-only: what the TV shows (no prices unless shown, no budget band, notes, phone or internal fields) |
| `GET` | `/api/public/youtube/callback` | Google OAuth callback (stores the studio channel refresh token) |
| `GET` | `/api/rates` | Rate book: current version, review state and version history |
| `PUT` | `/api/rates` | Owner / Estimator: edit rates and publish a new rate-book version |
| `POST` | `/api/rates/review` | Owner: mark starter rates reviewed (removes the banner) |
| `GET` | `/api/rates/versions/{n}` | One rate-book version |
| `GET` | `/api/rights/audit` | Owner: recent rights changes (one row per image) |
| `POST` | `/api/rights/bulk` | Owner: bulk Mark Public / Make private; confirm_count must equal the number of images changed; one audit row per image |
| `GET` | `/api/rights/images` | Owner: supplied catalogue images with filters (family, room, theme, audience, q); paged |
| `GET` | `/api/rights/summary` | Owner: rule summary — AI images eligible by rule, supplied images Public vs private |
| `GET` | `/api/room-recipes` | Room recipes: area type × 15 InDesign styles (300) with Ready / Draft / Missing and distinctness flags |
| `GET` | `/api/room-recipes/{rid}` | Room recipe (e.g. modern-1:master_bedroom): slots with default design, count + unit, size rule, alternatives count |
| `POST` | `/api/room-recipes/{rid}/apply` | Apply the recipe update to selected looks as new draft revisions (per-flat-type overrides kept; active revisions untouched) |
| `GET` | `/api/room-recipes/{rid}/looks` | Looks that use this room recipe; 'Update available' when the recipe changed since the look was built |
| `GET` | `/api/room-recipes/{rid}/options` | Designs offered for a recipe slot: approved for the category AND suited to the area type |
| `POST` | `/api/room-recipes/{rid}/slots` | Add or replace a recipe slot; default must be approved for the category and suited to the area; bumps the recipe version |
| `DELETE` | `/api/room-recipes/{rid}/slots/{slot_id}` | Remove a recipe slot (bumps the recipe version) |
| `GET` | `/api/roomplan/{sid}` | SEL1: this meeting's room plan (vibe, pattern, products with source labels; no prices) |
| `POST` | `/api/roomplan/{sid}/board-pick` | SEL1: staff pick the picture for a board's vibe item (per board, for everyone afterwards); undo=true puts the previous one back |
| `GET` | `/api/roomplan/{sid}/pictures` | SEL1 'Pick a picture': WoA (Interior Library) items of the same normalised category, searched by title |
| `POST` | `/api/roomplan/{sid}/skip` | SEL1: untick a vibe product (that category shows 'Not included'; Undo = /tick). Only a vibe product of a room of this flat |
| `POST` | `/api/roomplan/{sid}/tick` | SEL1: tick a vibe product back (also the Undo of an untick) |
| `GET` | `/api/settings/meeting-prices` | PRES4: is 'Allow prices in meetings' on, and may this user see the Show prices control |
| `PATCH` | `/api/settings/meeting-prices` | PRES4 Owner: 'Allow prices in meetings' (default OFF). Switching it either way turns Show prices off in every open meeting |
| `GET` | `/api/sim/flats-like/{tid}` | 'Same as flat …': other flats in this society to copy rooms from |
| `GET` | `/api/sim/flats/{fid}` | A flat: code, floor, rooms, uploads inherited from the tower / society (with hide switches) and its own |
| `PUT` | `/api/sim/flats/{fid}` | Edit a flat; when its details are shared, asks 'only this flat, or all N?' |
| `POST` | `/api/sim/flats/{fid}/copy` | Copy to flats: codes or a range ('403, 503–1503 step 100'); same rooms, sizes and own uploads; existing codes skipped |
| `POST` | `/api/sim/flats/{fid}/hide` | Hide / show one inherited upload for this flat only |
| `DELETE` | `/api/sim/links/{media}/{lid}` | Remove a video / walkthrough placed on a society, tower or flat |
| `GET` | `/api/sim/societies` | Societies (cards) with towers and flats counts |
| `POST` | `/api/sim/societies` | + Add society: name, area / city |
| `PATCH` | `/api/sim/societies/{sid}` | Rename a society / change its area |
| `GET` | `/api/sim/societies/{sid}` | A society: its towers and the uploads for all its towers |
| `POST` | `/api/sim/societies/{sid}/towers` | + Add tower: one name or a range ('T1–T6' → 6 towers) |
| `PATCH` | `/api/sim/towers/{tid}` | Rename a tower |
| `GET` | `/api/sim/towers/{tid}` | A tower: its flats (code, rooms summary, uploads) and the uploads for all its flats |
| `POST` | `/api/sim/towers/{tid}/flats` | + Add flat: code (floor from the code), rooms with sizes; ready to present after Save |
| `GET` | `/api/site/content` | Owner: public content blocks (en / hi) |
| `PUT` | `/api/site/content` | Owner: save public content blocks (public site updates without code) |
| `GET` | `/api/site/pageviews` | Owner: daily public page views (last N days) + top pages |
| `GET` | `/api/site/projects` | Owner: projects with their 'Show on website' state |
| `PATCH` | `/api/site/projects/{sid}` | Owner: 'Show on website' toggle for a project (default off) |
| `PATCH` | `/api/site/settings` | Owner: public prices on / off (default off); Experience Centre mode, media base and hosted tour link |
| `GET` | `/api/sites` | Sites (developments, houses, offices); search matches name or any alias |
| `POST` | `/api/sites` | Create a development, standalone house or office site |
| `GET` | `/api/sites/{sid}` | Site with towers, floors (in defined sequence) and coverage |
| `GET` | `/api/societies` | Societies with block, flat-type and flat counts |
| `GET` | `/api/societies/{sid}` | Society: blocks (flats and flat types per block), flat types (BHK, areas, flat counts), unmapped count |
| `POST` | `/api/societies/{sid}/flat-types` | Create a flat type in this society (code unique per society) with rooms: area type + size L × W ft |
| `GET` | `/api/societies/{sid}/flats/{label}` | Flat view: category tab (Minimal / Modern / Luxe) → its 5 InDesign styles side by side, room by room, with covers and prices |
| `POST` | `/api/societies/{sid}/looks` | Create InDesign looks for every flat type of the project; reports created, skipped and incomplete |
| `POST` | `/api/societies/{sid}/looks/activate` | Publisher / Owner: bulk-activate ready draft looks; the rest are listed with reasons |
| `GET` | `/api/societies/{sid}/matrix` | Project InDesign matrix: one row per flat type; per category its 5 styles with readiness, rooms filled, cover and indicative price (GST extra) |
| `GET` | `/api/societies/{sid}/unmapped` | Unmapped flats (no flat type) of the society |
| `POST` | `/api/spec-pdf/candidates/{cid}/crop` | PDF1: crop a candidate (fractions of the picture); the crop becomes the picture, the uncropped original is kept. No body clears it |
| `GET` | `/api/spec-pdf/candidates/{cid}/{variant}` | PDF1: a candidate picture — thumb / card (crop applied unless raw=1) or the uncropped original |
| `GET` | `/api/spec-pdf/jobs/{jid}` | PDF1: one PDF's job — progress while it runs; when done, the review set by page (candidates and 'Filtered out') |
| `POST` | `/api/spec-pdf/jobs/{jid}/add` | PDF1: 'Add N pictures' — the chosen candidates become Specific pictures on the PDF's place, each labelled with the PDF name and page |
| `GET` | `/api/spec-pdf/jobs/{jid}/original` | PDF1: download the original PDF, byte for byte |
| `POST` | `/api/spec-pdf/jobs/{jid}/retry` | PDF1: run a stopped PDF again (the stored original is reused — no new upload) |
| `POST` | `/api/spec-pdf/{kind}/{pid}` | PDF1: upload a catalogue PDF (≤ 200 MB, ≤ 300 pages) to a project / tower / flat — kept in Object Storage, processed in the background |
| `GET` | `/api/spec-pdf/{kind}/{pid}` | PDF1: 'PDFs on this place' — every PDF uploaded here with its progress or review state |
| `GET` | `/api/spec/flats/{fid}/resolved` | SPEC1: one flat's Specific pictures after inheritance, dedupe and hides, grouped by category and room (CAT1 order) — for INSP2 and the mobile app |
| `POST` | `/api/spec/items/bulk` | SPEC1: set category, room or level on many Specific pictures at once |
| `PATCH` | `/api/spec/items/{iid}` | SPEC1: edit category, room, level, caption or the 'Private to this place' flag — every flat shows the change at once |
| `POST` | `/api/spec/items/{iid}/archive` | SPEC1: archive — gone from every flat; restorable for 30 days |
| `GET` | `/api/spec/items/{iid}/flats` | SPEC1: 'Shown in N flats' — every flat the item reaches, by tower, hidden ones marked |
| `POST` | `/api/spec/items/{iid}/hide` | SPEC1: 'Hide from flats…' — hide (or restore, hidden=false) one item for the chosen flats only; never deletes it |
| `POST` | `/api/spec/items/{iid}/restore` | SPEC1: restore an archived Specific picture (within 30 days) |
| `GET` | `/api/spec/{kind}/{pid}` | SPEC1: the Specific pictures placed on this project / tower / flat, plus archived ones still restorable (30 days); on a flat also what it inherits |
| `POST` | `/api/spec/{kind}/{pid}/photos` | SPEC1: upload many photos to a project / tower / flat at once — category required (CAT1), room defaults to its first room; bad files are refused with a plain reason, the rest upload |
| `GET` | `/api/storage/supabase/health` | Owner: Supabase connection, private bucket vv-assets, plan per-file limit, usage (never returns the key) |
| `POST` | `/api/storage/supabase/mirror/{collection}` | Owner: Mirror a collection to Supabase (copy once by sha256, verify, switch reads; Emergent copy kept) |
| `GET` | `/api/storage/supabase/mirror/{collection}` | Owner: the latest mirror job of a collection (progress and per-file results) |
| `POST` | `/api/storage/supabase/sweep-tests` | Owner: delete test objects under fixture/ only (called at the end of test runs) |
| `PUT` | `/api/storage/supabase/switches` | Owner: turn new uploads to Supabase / Mirror on or off (both start off) |
| `POST` | `/api/storage/supabase/verify` | Owner: create/verify the private bucket, re-probe the plan's per-file limit, tiny fixture/ round trip |
| `GET` | `/api/studio` | Studio profile |
| `PUT` | `/api/studio` | Update studio profile (owner only) |
| `GET` | `/api/studio/assets/{aid}` | Image details: file name, uploader, time, hash, rights, where used |
| `PATCH` | `/api/studio/assets/{aid}` | Set image rights and audience |
| `GET` | `/api/studio/categories` | Category tree (staff) with state and design counts |
| `POST` | `/api/studio/categories` | Create a category (owner/designer) |
| `POST` | `/api/studio/categories/order` | Save sibling order |
| `GET` | `/api/studio/categories/similar` | Similar-name suggestions |
| `GET` | `/api/studio/categories/{cid}` | One category (merged IDs resolve to their target) |
| `PUT` | `/api/studio/categories/{cid}` | Update a category |
| `POST` | `/api/studio/categories/{cid}/clone` | Clone a branch as Draft (designs keep image rights/audience) |
| `POST` | `/api/studio/categories/{cid}/fields` | Add a custom field (new field version) |
| `PUT` | `/api/studio/categories/{cid}/fields/{fid}` | Edit a field (new field version) |
| `DELETE` | `/api/studio/categories/{cid}/fields/{fid}` | Remove a field |
| `GET` | `/api/studio/categories/{cid}/impact` | Impact list before retiring |
| `POST` | `/api/studio/categories/{cid}/merge` | Merge a duplicate into another; old ID stays an alias |
| `POST` | `/api/studio/categories/{cid}/retire` | Retire a category |
| `POST` | `/api/studio/designs` | Add a design inside a category (untitled = Draft) |
| `GET` | `/api/studio/meta` | Design-studio vocabularies |
| `GET` | `/api/studio/settings/indesign-view` | IND2: which InDesign Present shows — classic mood boards (default) or the card grid |
| `PUT` | `/api/studio/settings/indesign-view` | IND2: Owner sets the InDesign view (classic / cards); nothing is deleted either way |
| `POST` | `/api/studio/tree/publish` | Publish the tree as a numbered version |
| `GET` | `/api/studio/tree/versions` | Published tree versions |
| `POST` | `/api/studio/tree/versions/{n}/restore` | Restore a published tree version in one action |
| `POST` | `/api/studio/uploads` | Upload one photo (private original + derivatives) |
| `GET` | `/api/tags` | CAT1: the live tag list — five groups (Categories, Rooms, Styles, Materials, Colours) in the Owner's order; staff read, Owner writes |
| `POST` | `/api/tags` | CAT1: add a tag (Owner). Names are unique within a group; a category needs at least one room |
| `POST` | `/api/tags/assign` | CAT1: set a picture's category (Move to…, Owner / Designer). Writes only the tag link; the picture document is untouched. tag_id null clears it |
| `GET` | `/api/tags/counts` | CAT1: usage count of every tag (pictures, cards and boards tagged with it) |
| `GET` | `/api/tags/export` | CAT1: vv_option_types-style export regenerated from the live list (categories_by_room + every tag), for the Experience team |
| `GET` | `/api/tags/history` | CAT1: Tag history — who changed what, when, old → new; Undo within 30 days |
| `POST` | `/api/tags/history/{hid}/undo` | CAT1: undo a tag change within 30 days (Owner) |
| `GET` | `/api/tags/ignored` | CAT1: values deliberately not mapped — 'Ignored: internal design ids' (fit design ids such as modern-1, royal-3) |
| `POST` | `/api/tags/migrate` | CAT1: map every existing tag value to the live list (Owner; idempotent; writes only the tag links, never a picture or card) |
| `GET` | `/api/tags/of/{kind}/{ref_id}` | CAT1: the tags on one picture / card / board, with the live names (a rename shows at once) |
| `POST` | `/api/tags/reorder` | CAT1: set the order of a group's tags (Owner); lists, filters and Move to… follow it |
| `GET` | `/api/tags/unmapped` | CAT1: existing tag values that match no tag yet — the Owner maps them by adding a tag or an alias, then re-runs the migration |
| `PATCH` | `/api/tags/{tid}` | CAT1: rename a tag / set its Hindi name / rooms (Owner). Pictures keep the tag id, so nothing is rewritten |
| `POST` | `/api/tags/{tid}/delete` | CAT1: delete a tag (Owner). In use → move its pictures to another tag or leave them untagged; archived, Undo 30 days. Fit-engine rooms cannot be deleted |
| `POST` | `/api/tags/{tid}/merge` | CAT1: merge this tag into another (Owner): its pictures move, its name becomes an alias of the kept tag |
| `GET` | `/api/tags/{tid}/usage` | CAT1: how many pictures / cards use a tag, with examples (pictures first, with thumbnails) |
| `GET` | `/api/themes` | Themes: stable code with editable label, note, cover, hidden-draft flag |
| `PATCH` | `/api/themes/{code}` | Edit a theme label / note / cover (code never changes) |
| `POST` | `/api/towers/{tid}/flats` | MAS1: add one or many flats to a tower, picking the flat type from the master library (mirror flag per flat) |
| `GET` | `/api/towers/{tid}/floors` | MAS1: floors of a tower with flat counts (for edit / delete) |
| `GET` | `/api/trash` | MAS1: Recently deleted (not yet restored), newest first; families deleted by the Owner and revoked people included |
| `POST` | `/api/trash/restore/{tid}` | MAS1: restore a deleted record exactly as it was (Undo / Recently deleted) |
| `GET` | `/api/units/search` | Find a flat by number within a society (default: the first society); several blocks → choose a block first |
| `GET` | `/api/units/{uid_}` | Unit detail |
| `PATCH` | `/api/units/{uid_}` | Mark a unit mirrored / altered, or verify it for package use |
| `POST` | `/api/units/{uid_}/assign` | Assign a unit to a layout revision; returns before/after first, confirm to apply |
| `GET` | `/api/vb1/boards` | VB1: every vibe board this environment has — curated + Inspirational + colour palettes, deduplicated, as sectioned rows |
| `GET` | `/api/vb1/boards/{code}` | VB1 board detail: the untouched board picture, swatches, its room boards, 'In this board' (own crops + seen products) and 'Also in this vibe' by category |
| `GET` | `/api/vb1/room-fit` | VB1: the LIB1 room-fit table (category → room kinds) and a space-name matcher check |
| `GET` | `/api/vb1/search` | VB1 Vibe search (Studio): which families chose a vibe — by board name / code, style or colour; Front desk sees names and masked phones only |
| `GET` | `/api/vb1/settings` | VB1: InDesign shows only 'Vibe Board' unless the Owner brings back Designs / Home Vibe / Room by Room (hidden, never deleted) |
| `PATCH` | `/api/vb1/settings` | VB1 (Owner): bring back / hide the old InDesign sub-tabs |
| `GET` | `/api/vb1/usage` | VB1: per-board usage count for the Studio board cards — the same counting rule as Vibe search (families that still exist, one per flat) |
| `GET` | `/api/vb1/{sid}/state` | VB1: this meeting's flat rooms and which vibe board each room uses (its own, else Whole home) — for 'Use this vibe' |
| `GET` | `/api/vb2/sources` | VB2 Studio → Vibe Board sources: included / excluded per source with the reason, per board (read only) |
| `POST` | `/api/vb2/sources/recheck` | VB2 (Owner, Designer): re-check every cover picture now (free) |
| `GET` | `/api/vibe/best` | VIBE1 (REQ-1335): the approved Home vibe board that best matches an InDesign design's level, style and palette; vibe is null when none is approved (no fallback) |
| `GET` | `/api/vibe/best-all` | VIBE1: best-matching approved Home vibe board for every InDesign design at once (style_id → board or null) |
| `GET` | `/api/vibe/boards` | VIBE1 (REQ-1334): approved Home vibe boards with count and filters — level, style, room of origin, colour. Only eye-reviewed boards; no prices |
| `GET` | `/api/vibe/boards/{vid}` | VIBE1: one approved Home vibe board — rooms in order with each photo's exact credit |
| `POST` | `/api/vibe/boards/{vid}/move` | VIBE1: Move to… another Home vibe section (Owner, Designer). Label only; logged; Undo with /api/vibe/moves/{mid}/undo |
| `POST` | `/api/vibe/boards/{vid}/report` | VIBE1: Report a Home vibe board (any signed-in staff) — queued for the Owner |
| `GET` | `/api/vibe/by-board/{code}` | VIBE1 (REQ-1336): the approved Home vibe board of a room board, for 'See the whole home'; vibe is null when it has none |
| `GET` | `/api/vibe/codes` | VIBE1: room-board codes that have an approved Home vibe board (to show 'See the whole home' only where one exists) |
| `GET` | `/api/vibe/coverage` | VIBE1: Vibe coverage — counts by status and the 'Needs more rooms' list with the missing rooms named (these stay unpublished) |
| `POST` | `/api/vibe/moves/{mid}/undo` | VIBE1: Undo a Home vibe move (Owner, Designer) |
| `GET` | `/api/vibe/pack` | VIBE1 (add-only pack): every approved Home vibe board with its render asset and exact credits, for production import (Owner) |
| `POST` | `/api/vibe/pack/import` | VIBE1: import a Home vibe pack ADD-ONLY — boards whose id already exists are left exactly as they are (Owner) |
| `GET` | `/api/vibe/reports` | VIBE1: reported Home vibe boards (Owner) |
| `GET` | `/api/vv` | VV1: the Family Family module — the project with its tower cards ('37 of 48'), or null when not created yet |
| `PATCH` | `/api/vv/boards/{iid}` | IND4: name a board (Undo) |
| `POST` | `/api/vv/boards/{iid}/archive` | IND4: archive a board (Undo / restore for 30 days) or restore it (keeps the 20 limit) |
| `POST` | `/api/vv/boards/{iid}/hide` | IND4: hide a board from chosen flats (their meeting leaves it out) or show it again (Undo) |
| `POST` | `/api/vv/boards/{iid}/move` | IND4: move a board to another space of the flat (last in that space; refused when it already has 20) (Undo) |
| `POST` | `/api/vv/boards/{iid}/replace` | IND4: replace a board's picture — keeps its name, space and order (Undo) |
| `PUT` | `/api/vv/categories/order` | PROD1: save the order of a space's categories (all ids of one space) |
| `PATCH` | `/api/vv/categories/{cid}` | PROD1: rename a category or set 'Allow several' (e.g. Wardrobe ×2, used by Phase 7's heart rules) |
| `DELETE` | `/api/vv/categories/{cid}` | PROD1: remove a category — archives it and its products (Undo / Recent changes for 30 days) |
| `PUT` | `/api/vv/categories/{cid}/default` | PROD1: mark the category's only 'In walkthrough' product (null → the first in order, 'First product') |
| `POST` | `/api/vv/categories/{cid}/products` | PROD1: add pictures (many at once) as products of a category — max 100 incl. shared; same picture → 'Already in <Category>' |
| `PUT` | `/api/vv/categories/{cid}/products/order` | PROD1: save the order of a category's own products (shared ones follow) |
| `POST` | `/api/vv/changes/{cid}/undo` | VV1: undo a bulk add (paste) within 30 days — flats used since stay |
| `POST` | `/api/vv/copy/apply` | COPY1: run the batch in the background (poll GET /batches/{id} for '<done>/<total> targets'); real Family Family needs confirm_text |
| `GET` | `/api/vv/copy/batches/{bid}` | COPY1: a batch — progress, per-target counts, failed targets, Undo state |
| `POST` | `/api/vv/copy/batches/{bid}/retry` | COPY1: run the failed targets again |
| `POST` | `/api/vv/copy/batches/{bid}/undo` | COPY1: Undo within 30 days — removes what was added, restores what was replaced ('Undo expired' after) |
| `GET` | `/api/vv/copy/history` | COPY1: Copy history — who, when, source → targets, counts, mode, Undo state |
| `POST` | `/api/vv/copy/move/{iid}` | COPY1: Move to tower / project (siblings inherit it) or Move down to one model — link-based, Undo via the batch |
| `POST` | `/api/vv/copy/preview` | COPY1: per-target counts to add / replace / skip (spaces, categories, patterns, products, links, plans) and unmatched names |
| `GET` | `/api/vv/copy/source/{kind}/{sid}` | COPY1: the source as a tree for 'Choose' — spaces → categories → patterns / products (ids, names, pictures), with counts |
| `GET` | `/api/vv/copy/targets/{site_id}` | COPY1: what a project offers as targets — models (flats), towers, the project, independent homes (flats with no model) |
| `GET` | `/api/vv/copy/used-in/{iid}` | COPY1: where a pattern / product shows — models (tower), towers, flat count; linked copies included |
| `GET` | `/api/vv/coverage` | PRE4 Owner: per tower and model — total assets, used by flats, shown in Inspirational (read-only) |
| `GET` | `/api/vv/customers` | VVC1: Customers of Family Family (search name / phone / flat code; filter tower, stage) — masked phones, no prices |
| `GET` | `/api/vv/customers.csv` | VVC2: Customers as CSV (Owner / Sales Manager) — name, ref, stage, flats, members, primary phone, next step; no prices |
| `GET` | `/api/vv/customers/{fid}` | VVC1: customer profile — members + primary contact, stage + log, notes / contact log, connected flats, attachments (no prices) |
| `PATCH` | `/api/vv/customers/{fid}` | VVC1: edit name, primary phone (duplicate check) and members (name, relation, phone, email, one primary) |
| `POST` | `/api/vv/customers/{fid}/archive` | VVC1: archive / unarchive a customer (Owner / Sales Manager) |
| `POST` | `/api/vv/customers/{fid}/delete` | VVC1: delete a customer (Owner / Sales Manager; soft, Undo = restore). Refused once it has a confirmed book |
| `POST` | `/api/vv/customers/{fid}/files` | VVC1: attach a PDF or photo (≤ 20 MB) — stored in object storage, never Base64 in the database |
| `GET` | `/api/vv/customers/{fid}/files/{xid}` | VVC1: open an attachment inline |
| `DELETE` | `/api/vv/customers/{fid}/files/{xid}` | VVC1: remove an attachment from the profile |
| `POST` | `/api/vv/customers/{fid}/flats` | VVC1: connect a flat (tower → flat). One owner family per flat: an owned flat → 409 'belongs to … — Move here?'; move=true (Owner / Sales Manager) moves it |
| `POST` | `/api/vv/customers/{fid}/flats/{unit_id}/undo-move` | VVC1: Undo a Move here — the flat goes back to the family it came from |
| `POST` | `/api/vv/customers/{fid}/flats/{unit_id}/unlink` | VVC1: unlink a flat (Undo = connect it again) |
| `GET` | `/api/vv/customers/{fid}/hearts` | VVC2: hearts summary by room for each connected flat (read from selections) |
| `POST` | `/api/vv/customers/{fid}/log` | VVC1: add a note or a contact entry (call, visit, WhatsApp, email) — saved with author and time |
| `GET` | `/api/vv/customers/{fid}/meetings` | VVC2: meetings — date, staff, flat, duration, furthest chapter |
| `POST` | `/api/vv/customers/{fid}/next` | VVC2: next step — a date + a note; the Customers list shows Due today / Overdue on that date (empty date clears it) |
| `POST` | `/api/vv/customers/{fid}/present` | VVC2: start / resume the meeting for one VV flat of this customer (several flats → unit_id required); content resolves flat → model → tower → project |
| `POST` | `/api/vv/customers/{fid}/restore` | VVC1: Undo a customer delete |
| `POST` | `/api/vv/customers/{fid}/stage` | VVC1: change stage (Lead → Visit booked → Presented → Confirmed → Handover) — logged with who / when |
| `POST` | `/api/vv/customers/{fid}/unadopt` | VVC1 Owner: Undo a move into Family Family (the family goes back to Families) |
| `GET` | `/api/vv/customers/{fid}/versions` | VVC2: confirmed book versions (newest first) with a PDF link |
| `GET` | `/api/vv/customers/{fid}/versions/{vid}/pdf` | VVC2: a confirmed version's PDF, byte-for-byte (opens in the in-app viewer) |
| `GET` | `/api/vv/customers/{fid}/visits` | VVC2: this customer's visits (the existing visits engine), newest first |
| `GET` | `/api/vv/families/{fid}/home-boards` | IND4 (meeting): InDesign → 'Home ♥' — spaces with boards; empty → the tab is hidden |
| `PATCH` | `/api/vv/flats/{fid}` | VV1: edit a flat's code or floor ('Already added' when the new code is taken in this tower) |
| `DELETE` | `/api/vv/flats/{fid}` | VV1: remove a flat — refused 'Used by <family> — can't remove' when a family, meeting or selection uses it |
| `PUT` | `/api/vv/flats/{fid}/own` | MOD1: a flat's own walkthrough (tour_links kind flat) / gallery link, used before its model's |
| `GET` | `/api/vv/flats/{fid}/pack` | MOD1: a flat's resolved pack — walkthrough, gallery, plans, spaces: flat's own → model → tower → project (each says where it came from) |
| `GET` | `/api/vv/focus` | VV1: Focus project — ON: Studio home and Present pickers open on Family Family first (default ON) |
| `PUT` | `/api/vv/focus` | VV1: Owner switches Focus project ON / OFF |
| `DELETE` | `/api/vv/items/{iid}` | FIX1: delete a pattern / product (soft, Undo, restorable 30 days); refused when a family uses it |
| `POST` | `/api/vv/items/{iid}/restore` | FIX1: bring back a deleted pattern / product (within 30 days) |
| `GET` | `/api/vv/meet/{sid}` | VVC2: the VV meeting bar — family, tower flat and the profile to return to |
| `GET` | `/api/vv/models/{mid}` | MOD1: a model — Spaces · Walkthrough · Gallery · Plans, completeness checklist, used by |
| `PATCH` | `/api/vv/models/{mid}` | MOD1: rename a model / set its flat type |
| `DELETE` | `/api/vv/models/{mid}` | MOD1: delete an unused model; refused 'Used by N flats — remove it from them first' (Archive instead) |
| `POST` | `/api/vv/models/{mid}/archive` | MOD1: archive (hidden from dropdowns; flats keep it) or bring back |
| `GET` | `/api/vv/models/{mid}/boards` | IND4: 'Upload custom InDesigns' — every space of the flat with its boards ('n / 20'), archived apart |
| `POST` | `/api/vv/models/{mid}/confirm` | MOD1/FIX1: Mark ready — needs the essentials (a space + walkthrough or gallery); other gaps stay as advice |
| `GET` | `/api/vv/models/{mid}/deleted` | FIX1: patterns / products of a model deleted in the last 30 days (restorable) |
| `GET` | `/api/vv/models/{mid}/gallery` | GAL1: the model's gallery — photos in Present order with their space, rooms from the link, Not mapped rooms |
| `PUT` | `/api/vv/models/{mid}/gallery` | MOD1: the model's gallery link (blank clears) |
| `POST` | `/api/vv/models/{mid}/gallery/import` | GAL1: Import from link — tour.js rooms, gallery photos and plan PDFs, each stored once by sha256; unreadable → nothing changes |
| `PUT` | `/api/vv/models/{mid}/gallery/map` | GAL1: Map rooms — put a link room under a space, Skip it, or clear (back to automatic) |
| `PUT` | `/api/vv/models/{mid}/gallery/order` | GAL1: reorder the photos (Present follows this order) |
| `POST` | `/api/vv/models/{mid}/gallery/photos` | GAL1: add a photo by hand to a space (PNG / JPG / WEBP ≤ 15 MB) — stored once by sha256 |
| `DELETE` | `/api/vv/models/{mid}/gallery/photos/{iid}` | GAL1: remove a photo from the gallery (the stored file is kept; Undo) |
| `POST` | `/api/vv/models/{mid}/gallery/refresh` | GAL1: Refresh from link — reads the link again and previews added / changed / removed photos (nothing applied yet) |
| `POST` | `/api/vv/models/{mid}/gallery/refresh/{pid}/apply` | GAL1: apply a Refresh preview (Undo after) |
| `POST` | `/api/vv/models/{mid}/gallery/undo` | GAL1: Undo the last import / refresh / removal — the gallery goes back exactly as it was |
| `GET` | `/api/vv/models/{mid}/indesign-type` | IND2: the model's InDesign type (auto-guessed from its bedrooms until set) and the flat types to choose from |
| `PUT` | `/api/vv/models/{mid}/indesign-type` | IND2: set the model's InDesign type (empty = back to the automatic guess) |
| `GET` | `/api/vv/models/{mid}/patterns` | PAT1: patterns of every space of a model ('2 / 10'), default marked, archived ones apart |
| `POST` | `/api/vv/models/{mid}/pdfs` | PDF2: drop a catalogue PDF on a model space (patterns), a product category (products) or a space with 'Sort into categories' — queued for the PDF1 worker |
| `GET` | `/api/vv/models/{mid}/pdfs` | PDF2: this model's catalogue PDFs with page progress / review state |
| `POST` | `/api/vv/models/{mid}/plans/{kind}` | MOD1: upload the 2D or 3D plan (image or PDF, max 25 MB) to Object Storage with thumbnails |
| `DELETE` | `/api/vv/models/{mid}/plans/{kind}` | MOD1: remove the 2D / 3D plan from the model (the stored file is kept) |
| `GET` | `/api/vv/models/{mid}/plans/{kind}/file` | MOD1: open the stored plan file (original image or PDF) |
| `GET` | `/api/vv/models/{mid}/products` | PROD1: categories of every space of a model with counts ('11 / 100') and suggestions — products load per space |
| `PUT` | `/api/vv/models/{mid}/spaces` | MOD1: save the spaces in order (add, rename, reorder, remove, sizes ft or m) — one call |
| `POST` | `/api/vv/models/{mid}/spaces/{sid}/boards` | IND4: add pictures (JPG / PNG / WebP, many at once, ≤ 25 MB) as boards of a space — max 20; duplicates skipped |
| `PUT` | `/api/vv/models/{mid}/spaces/{sid}/boards/order` | IND4: save the order of a space's boards (Undo) |
| `POST` | `/api/vv/models/{mid}/spaces/{sid}/categories` | PROD1: add product categories to a space (suggestion toggles + 'Add another'); existing names skipped |
| `PUT` | `/api/vv/models/{mid}/spaces/{sid}/default` | PAT1: mark the space's only 'In walkthrough' pattern (null → the first in order) |
| `PUT` | `/api/vv/models/{mid}/spaces/{sid}/order` | PAT1: save the order of a space's own patterns (shared ones follow) |
| `POST` | `/api/vv/models/{mid}/spaces/{sid}/patterns` | PAT1: add pictures (JPG / PNG / WebP, many at once) as patterns of a space — max 10 incl. shared; HEIC → 'Save it as JPG' |
| `GET` | `/api/vv/models/{mid}/spaces/{sid}/products` | PROD1: one space's categories with their products (default marked, source labelled) and archived ones |
| `POST` | `/api/vv/models/{mid}/unconfirm` | FIX1: Owner moves a Ready model back to In progress |
| `PUT` | `/api/vv/models/{mid}/walkthrough` | MOD1: the model's walkthrough link + default mode (tour_links kind model); Auto walk / Gallery previews |
| `PATCH` | `/api/vv/patterns/{iid}` | PAT1: save a pattern's title / notes |
| `POST` | `/api/vv/patterns/{iid}/archive` | PAT1: archive (Undo / restore for 30 days) or restore a pattern |
| `POST` | `/api/vv/patterns/{iid}/hide` | PAT1: hide a pattern from chosen flats (their packs leave it out) or show it again |
| `POST` | `/api/vv/patterns/{iid}/replace` | PAT1: replace a pattern's picture — keeps its title, notes, order and default mark |
| `PATCH` | `/api/vv/pdfs/candidates/{cid}` | PDF2: edit a picture's name / size or choose its space / category before Add |
| `POST` | `/api/vv/pdfs/candidates/{cid}/box` | PDF power-up: drag to fix a picture's box on its page (fractions of the page as shown) — the picture is cut again from the page image; Undo keeps the old one |
| `POST` | `/api/vv/pdfs/candidates/{cid}/box/undo` | PDF power-up: Undo the last box change of a picture |
| `GET` | `/api/vv/pdfs/{jid}` | PDF2: review set — pages with image-only cards, suggestions (free + AI chips), the chosen space / category / name / size |
| `POST` | `/api/vv/pdfs/{jid}/add` | PDF2: 'Add N as products / patterns' — once, into the chosen space / category, each labelled 'PDF name · p.N'; duplicates and limits refused |
| `GET` | `/api/vv/pdfs/{jid}/ai` | PDF2: Improve with AI — estimate (calls, dollars, cap $0.50) and the last run's state; nothing runs from here |
| `POST` | `/api/vv/pdfs/{jid}/ai/run` | PDF2 + power-up: run Improve with AI (Gemini 3 Flash vision per page; pages below 60 % confidence → Claude Opus 5.5) — only on tap; stops before passing $0.50 for this PDF and keeps partial results |
| `POST` | `/api/vv/pdfs/{jid}/assign` | PDF2: bulk set space + category for chosen pictures (or accept their AI suggestions) |
| `POST` | `/api/vv/pdfs/{jid}/pages/{n}/reread` | FIX1: Re-read page — rebuild only this page's pictures (ones already added stay) |
| `POST` | `/api/vv/products/bulk` | PROD1: bulk edit — set material / finish / notes / size for selected products (Undo sets each back) |
| `PATCH` | `/api/vv/products/{iid}` | PROD1: save a product's details — name, W × D × H cm (shown also in ft-in), material, finish, notes, brand / source |
| `POST` | `/api/vv/products/{iid}/archive` | PROD1: archive (Undo / restore for 30 days) or restore a product |
| `POST` | `/api/vv/products/{iid}/hide` | PROD1: hide a product from chosen flats (their packs leave it out) or show it again |
| `POST` | `/api/vv/products/{iid}/replace` | PROD1: replace a product's picture — keeps its details, order and default mark |
| `POST` | `/api/vv/projects` | VV1: Create Family Family — the project (site kind development) with towers Aqua 48 · Family 144 · Family 144 · Family 72 · Aries 72 · Orion 48; no flats |
| `GET` | `/api/vv/projects/{pid}/adoptable` | VVC1 Owner: families outside Family Family to move in (search name / phone / ref) |
| `POST` | `/api/vv/projects/{pid}/customers` | VVC1: Add customer — a VV-scoped family (the same family engine); a phone already on any family → 409 with that family |
| `POST` | `/api/vv/projects/{pid}/customers/adopt` | VVC1 Owner: move an existing family into Family Family — sets its scope only (Undo = /customers/{fid}/unadopt) |
| `GET` | `/api/vv/projects/{pid}/flat-picker` | VVC1: tower → flat picker (search by flat code) with each flat's owner family |
| `GET` | `/api/vv/projects/{pid}/tower-stats` | VVC2: per tower — customers, presented, confirmed (VV customers on its flats) |
| `GET` | `/api/vv/projects/{sid}` | VV1: a Family Family project (also a fixture test project) with tower cards |
| `PATCH` | `/api/vv/projects/{sid}` | VV1: rename the project (shown everywhere: cards, pickers, Present) |
| `GET` | `/api/vv/projects/{sid}/changes` | VV1: recent changes (30 days) — who and when for every add, paste, edit, remove and link change |
| `PUT` | `/api/vv/projects/{sid}/walkthrough` | VV1: save the project's walkthrough link (tour_links kind project) |
| `POST` | `/api/vv/shared/{kind}/{oid}/categories` | PROD1: add shared categories for a space name on a tower or the project |
| `PUT` | `/api/vv/shared/{kind}/{oid}/order` | PAT1: save the order of shared patterns for a space name |
| `GET` | `/api/vv/shared/{kind}/{oid}/patterns` | PAT1: shared patterns of a tower or the project, by space name |
| `POST` | `/api/vv/shared/{kind}/{oid}/patterns` | PAT1: add shared patterns for a space name on a tower or the project (shown on matching spaces 'From tower' / 'From project') |
| `GET` | `/api/vv/shared/{kind}/{oid}/products` | PROD1: shared categories + products of a tower or the project, by space name |
| `PATCH` | `/api/vv/towers/{tid}` | VV1: rename a tower or change its target |
| `GET` | `/api/vv/towers/{tid}` | VV1: a tower — its flats grouped by floor (search by code), counter, walkthrough and recent changes |
| `POST` | `/api/vv/towers/{tid}/apply-model` | MOD1: set the model of one or many flats (only model_id is stored — no files or items copied); Undo 30 days |
| `POST` | `/api/vv/towers/{tid}/flat-type` | VV1: set the flat type (layout) for one or many selected flats; blank clears it |
| `POST` | `/api/vv/towers/{tid}/flats` | VV1: Add flat — one code, floor read from the code; 'Already added' for a duplicate; asks before passing the target |
| `POST` | `/api/vv/towers/{tid}/models` | MOD1: Create model flat — from a reference flat of this tower; Draft 'Model <code>' that the reference flat uses |
| `GET` | `/api/vv/towers/{tid}/models` | MOD1: the tower's models with 'Used by N flats' (archived too, flagged) |
| `POST` | `/api/vv/towers/{tid}/paste` | VV1: Paste codes — add only the new ones (and unreadable under 'Floor not set' when chosen); Undo from Recent changes for 30 days |
| `POST` | `/api/vv/towers/{tid}/paste/preview` | VV1: Paste codes — preview: new (with floor), duplicate ('Already added'), unreadable ('Floor not set' option) |
| `PUT` | `/api/vv/towers/{tid}/walkthrough` | VV1: save the tower's walkthrough link (tour_links kind tower); a bad link saves with 'Couldn't open this link — check it' |
| `GET` | `/api/vv/units/{unit_id}/customer` | VVC1: the VV flat dialog — its owner family (Open profile) or none (Connect customer) |
| `GET` | `/api/woa/guest` | Guest board (hearts saved with no family open) |
| `POST` | `/api/woa/guest` | Heart an item onto the guest board (toggle) |
| `POST` | `/api/woa/guest/attach` | Attach the guest board to a family: favourites move to that family's selection; the board empties |
| `GET` | `/api/woa/items` | Product grid (48 per page): filter by room / category / level / search / colour / material; Public-safe mode; 'Fits your flat' when a family is open |
| `POST` | `/api/woa/lib1-rebuild` | LIB1-W: Owner rebuilds the LIB1 WoA items from the current LIB1 aisles (free) |
| `GET` | `/api/woa/lib1-switch` | LIB1-W: is LIB1 shown in World of Aesthetics (Owner switch woa_lib1, default ON) + what it adds |
| `PUT` | `/api/woa/lib1-switch` | LIB1-W: Owner turns LIB1 in World of Aesthetics on / off (off = exactly the old aisles, instantly) |
| `GET` | `/api/woa/menu` | World of Aesthetics top menu: Shop by room · Shop by category · Mood boards & colours · Inspiration & films, with counts |
| `GET` | `/api/woa/recent` | Recently viewed products (this staff member) |
| `GET` | `/api/woa/report/most-favourited` | Owner: most favourited products across families and guest boards |
