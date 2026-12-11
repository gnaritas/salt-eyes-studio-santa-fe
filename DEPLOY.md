# Salt Eyes Studio — Santa Fe NM — deploy record (t_e5083a01, 2026-11-27)

Shop: Salt Eyes Studio, fine-jewelry studio (fine jewelry, workshops, maker gathering space),
1701 Lena St, Santa Fe, NM 87505 (Lena Street arts district). Opened November 14, 2026
(openingsbuzz press entry; address + opening date + blurb sourced from the card's verified facts).

## Topology
- GitHub: https://github.com/gnaritas/salt-eyes-studio-santa-fe (public, no secrets)
- Railway: CO-HOSTED inside shell project `the-plain-bar`
  (project 604a72a9-09eb-4169-920d-e64619651640, env 693ac1d9-8b77-41d9-8735-67e7777cb9d0)
  — account project cap hit again 2026-11-27 (61 projects); serviceCreate flow per
  build-pitfalls co-host mechanics.
- Service: salt-eyes-studio-santa-fe-demo — 6eed4114-224c-4001-87ab-75e51620be73
- Origin/preview: https://salt-eyes-studio-santa-fe-demo.up.railway.app (canonical pinned,
  written -demo-first, no re-pin; verified live==local sha256 on all files)
- lane.db: deploys + services rows via sites_agency_state.py, export+verify IDENTICAL
- BREVO_API_KEY set on service (xkeysib substring extract), relay proven MAILSENT 201
  <202611272239.76615055078@smtp-relay.mailin.fr> (303→/thanks)

## Site
Template-v2, 9 pages: / /fine-jewelry /workshops /gathering-space /visit /contact /privacy
+ thanks + 404. Facts-only copy: NO hours, NO prices, NO owner name in copy (ZoomInfo
"Kristi Frank Montano" is unverified prior — omitted per zero-invented-facts rule; email
kristi@self-published is used as contact only). Obsidian night + salt-pearl serif, gold
hairlines + Santa Fe turquoise; eye/marquise glyph; og.png 1200x630 PIL-built.
JSON-LD: JewelryStore on home + Service nodes + FAQPage + BreadcrumbList; keyless map
embeds on visit/contact; noindex on every page (demo host).

## Gates
- _verify.py: fail[] warn[] (local + live)
- render-sweep: DOM gates PASS 9 pages x 2 viewports; vision battery 18 shots + og.png —
  all CLEAN after two fixes (footer address-echo line → arts-district line; footer IG-handle
  dup reworded); all clip claims died under rect probes + native-res 3x nav-band crop
  (VERDICT: CLEAN). Evidence: sites/salt-eyes-studio-santa-fe/shots/ + vision-results.json
- Sibling brand: saltgrassjewelry.com is Salt Grass Jewelry's live Shopify site (sister, not
  this studio's); owner email kristi@saltgrassjewelry.com self-published there.
