# Code closure (computed, not hand-picked)

Frontend entry points: `pages/p5/Present.jsx`, `pages/p5/Tv.jsx`, `pages/vv/VvModel.jsx`, `pages/vv/VvTower.jsx`, `pages/vv/VeenaVatika.jsx`, `pages/vv/VvPdf.jsx`, `components/cus/ConfirmedSelections.jsx`, `pages/hj1/HomeJewels.jsx`, `pages/studio/VibeSources.jsx`

Frontend files: 152 · npm packages: @/components, @/lib, @google/model-viewer, @radix-ui/react-alert-dialog, @radix-ui/react-dialog, @radix-ui/react-dropdown-menu, @radix-ui/react-popover, @radix-ui/react-select, @radix-ui/react-switch, axios, class-variance-authority, clsx, lucide-react, react, react-dom, react-router-dom, sonner, tailwind-merge

Asset imports left out (supply your own): none

Backend entry modules: `selection`, `families`, `card1`, `hrt1`, `pre5`, `book1`, `book1_pdf`, `book2`, `design3`, `design3_pdf`, `meet3`, `note1`, `note2`, `pat1`, `ind4`, `pdf1`, `pdf2`, `copy1`, `mod1`, `vb1`, `vb2`, `hj1`, `hj3`, `present2`, `vv1`, `vvc1`, `ind2`, `conf2`, `sel1`, `insp6`

Backend modules added because the frontend closure calls their API (computed from the `api.<verb>("/…")` calls): `book1`, `book2`, `card1`, `cardmove`, `cat1`, `copy1`, `designs`, `drm1`, `families`, `fit`, `fix1`, `fm1`, `gal1`, `hj1`, `hj2`, `hj2b`, `hj3`, `hj4`, `hrt1`, `ind2`, `ind4`, `insp1`, `insp2`, `live1`, `lookfilm`, `mas1`, `meet3`, `meetings`, `mod1`, `moods`, `note1`, `note2`, `pat1`, `pdf1`, `pdf2`, `pictures`, `pinterest_src`, `pool1`, `pre4`, `pre5`, `pres2`, `pres3`, `present2`, `prod1`, `roomplan`, `routes_calc`, `routes_library`, `selection`, `selprice`, `selreview`, `share`, `spec1`, `vb1`, `vb2`, `vibe1`, `vv1`, `vvc1`, `vvc2`, `woa`, `woa_lib1`

Frontend API calls with no route in the package (platform shell — sign-in — is excluded on purpose): none

Backend modules: 97 · third-party: PIL, bcrypt, bson, dotenv, emergentintegrations, fastapi, fitz, httpx, imageio_ffmpeg, jwt, motor, numpy, pillow_heif, playwright, pydantic, pymongo, pymupdf, qrcode, rapidocr, reportlab, requests, starlette

Optional platform modules imported inside functions only (not copied; those feature paths need your own implementation or stay off): `brand`, `cont1`, `cus1`, `demo`, `diskguard`, `eng0`, `eng0_ai`, `eng0_owner_plan`, `exp6`, `fakesweep`, `fm2b`, `fresh1`, `hj5`, `importers.ceiling`, `ind3`, `leads`, `lib1`, `lib1_live`, `pdf_estimate`, `pictures_auto`, `pictures_clip`, `pictures_pack`, `pictures_quality`, `posters`, `proof`, `selpdf_v2`, `sto3`, `vibe1_compose`, `visits`, `web2`

Redaction: demo / seed person names, e-mail addresses, test-fixture markers and environment-specific values in the copied code are replaced by neutral placeholders (Family, user@example.com, fixture, <env>).


Asset / data files the code refers to by name but which are not shipped (supply your own or leave the feature off):
- `/customers.csv`
- `/export.csv`
- `/hj2/export.csv`
- `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf`
- `/usr/share/fonts/truetype/freefont/FreeSerif.ttf`
- `/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf`
- `Cormorant_Garamond_ital_wght_1_500.ttf`
- `Cormorant_Garamond_wght_500.ttf`
- `DejaVuSans-Bold.ttf`
- `DejaVuSans.ttf`
- `Manrope_wght_400.ttf`
- `Manrope_wght_600.ttf`
- `VV_Interior_V3_Emergent_Master.pdf`
- `book.pdf`
- `catalogue.pdf`
- `home-jewels.csv`
- `plan3d.jpg`
- `plan_v4_ledger.csv`
- `pocket_ledger_800.csv`


Environment variable NAMES the included code reads (values are never shipped):
- `APP_BUILD`
- `APP_URL`
- `DB_NAME`
- `EMERGENT_LLM_KEY`
- `EMERGENT_STORAGE_KEY`
- `EXPERIENCE_PREVIEW_HOST_SUFFIX`
- `GAL1_ALLOW_LOOPBACK`
- `GOOGLE_YT_CLIENT_ID`
- `GOOGLE_YT_CLIENT_SECRET`
- `INTEGRATION_PROXY_URL`
- `JWT_SECRET`
- `MONGO_URL`
- `PDF_OCR_ENGINE`
- `PDF_OCR_NEED_MB`
- `PEXELS_API_KEY`
- `PIXABAY_API_KEY`
- `PUBLIC_BASE_URL`
- `REACT_APP_BACKEND_URL`
- `SEED_STAFF_PASSWORD`
- `SUPABASE_SERVICE_ROLE_KEY`
- `SUPABASE_URL`
- `UNSPLASH_ACCESS_KEY`
- `VV_FAKE_STORE`
- `VV_SEED_TEST_ACCOUNTS`
- `VV_SOURCE_DIR`
- `VV_TESTS`
