## README.md

*   **[High] Unexplained deviation**: The same seed identifies different works in the renderer, stored plate, and public register.
    *   Design: README.md:3 says the seed is the work id; README.md:6 uses seed `20261004` for Clifford.
    *   Code: render.py:74 derives parameters from the seed; plates/2026-10-04.json:3 identifies that seed as de Jong, while public/index.html:53 identifies it as Clifford with different parameters.
    *   Priority: A reader cannot reliably reproduce or identify the work from its seed.
    *   Proposed action: Accept deviation

## wiki/Plates.md

*   **[High] Unexplained deviation**: The stored plate for the canon seed is de Jong with different parameters from the documented Clifford canon.
    *   Design: wiki/Plates.md:10 and wiki/Plates.md:17 identify `20261004` as Clifford with parameters -1.4, 1.6, 1.0, 0.7.
    *   Code: plates/2026-10-04.json:3 and plates/2026-10-04.json:5 record de Jong and -2.033, -0.831, 0.869, 0.945; render.py:74 derives parameters from the seed instead of selecting the canon parameters.
    *   Priority: A reader attempting to reproduce the canon plate gets a different work.
    *   Proposed action: Accept deviation
*   **[Medium] Unexplained deviation**: The plate is inset and rounded on phones, and the plate view has no ledger under the stage.
    *   Design: wiki/Plates.md:21 specifies a full-bleed plate below 720px and a ledger under the stage.
    *   Code: public/index.html:17 and public/index.html:32 add horizontal padding and rounded canvas corners; public/index.html:109 renders the plate and metadata without a ledger.
    *   Priority: The documented mobile composition is visibly different for phone users.
    *   Proposed action: Code change
*   **[Low] Unexplained deviation**: Gilt appears outside the equation.
    *   Design: wiki/Plates.md:23 reserves gilt for the equation.
    *   Code: public/index.html:30, public/index.html:37, public/index.html:40 and public/index.html:131 apply gilt to navigation, selected controls and the plate.
    *   Priority: This changes the documented visual treatment but does not prevent navigation.
    *   Proposed action: Design correction

## skills/mobile-plate/SKILL.md

*   **[High] Unexplained deviation**: Appending a plate to the JSON ledger does not add it to the deployed register or its cold plate view.
    *   Design: skills/mobile-plate/SKILL.md:16 and skills/mobile-plate/SKILL.md:18 specify cold plate addresses and appending new plates to `plates.json`.
    *   Code: vercel.json:11 rewrites plate routes to public/index.html, whose hardcoded list is at public/index.html:52; public/index.html:87 falls back to the first plate for an unknown id rather than loading public/plates.json.
    *   Priority: Newly appended plates are unavailable at their documented addresses and can display the wrong work.
    *   Proposed action: Code change
*   **[Medium] Unexplained deviation**: The phone plate is inset and rounded, with no ledger beneath it.
    *   Design: skills/mobile-plate/SKILL.md:13 specifies a full-bleed plate and ledger underneath below 720px.
    *   Code: public/index.html:17 and public/index.html:32 inset and round the canvas; public/index.html:109 renders no ledger in the plate view.
    *   Priority: The primary mobile layout differs from the specified presentation.
    *   Proposed action: Code change
*   **[Medium] Unexplained deviation**: Archive filter buttons are shorter than the required touch target.
    *   Design: skills/mobile-plate/SKILL.md:13 requires 44px rows and skills/mobile-plate/SKILL.md:3 describes a phone cut; wiki/Plates.md:21 specifies 44px targets for this skill.
    *   Code: public/index.html:36 sets filter buttons to a 36px minimum height, and public/index.html:103 renders them as buttons.
    *   Priority: Small touch targets make filtering harder on a phone.
    *   Proposed action: Code change
*   **[Medium] Unexplained deviation**: Reduced motion still draws only two small batches of attractor points instead of skipping the draw-in.
    *   Design: skills/mobile-plate/SKILL.md:17 says reduced motion skips the draw-in.
    *   Code: public/index.html:194 draws 40 points per reduced-motion frame and public/index.html:216 stops after two frames.
    *   Priority: Reduced-motion users receive a substantially incomplete attractor plate.
    *   Proposed action: Code change
*   **[Low] Missing implementation**: Pointer, focus-visible and active states do not all reveal gilt.
    *   Design: skills/mobile-plate/SKILL.md:14 requires each of these states to reveal gilt.
    *   Code: public/index.html:21 sets only a background for `.row:active`; a search of public/index.html for `focus-visible` and `:hover` finds no corresponding rules.
    *   Priority: The documented interaction feedback is missing, though browser focus behavior may still be available.
    *   Proposed action: Code change

## skills/rea-video-decompose.md

No drift detected.

## skills/vellum-cut.md

*   **[High] Unexplained deviation**: Adding entries to `public/plates.json` does not update the register.
    *   Design: skills/vellum-cut.md:14 says new plates append to `public/plates.json`.
    *   Code: public/index.html:52 hardcodes the list used by public/index.html:92 and public/index.html:107; vercel.json:11 routes plate views to that page.
    *   Priority: New entries are absent from the live register and cannot be selected there.
    *   Proposed action: Code change
*   **[Medium] Unexplained deviation**: The phone plate is inset and rounded instead of edge to edge, and its view lacks a ledger below it.
    *   Design: skills/vellum-cut.md:7 and skills/vellum-cut.md:12 require an edge-to-edge square and a ledger beneath the plate.
    *   Code: public/index.html:17 and public/index.html:32 inset and round the canvas; public/index.html:109 renders no ledger in the plate view.
    *   Priority: The main phone presentation differs from the documented cut.
    *   Proposed action: Code change
*   **[Medium] Unexplained deviation**: Filter controls are below 44px and secondary body text is below 16px.
    *   Design: skills/vellum-cut.md:9 requires targets of at least 44px and body type of 16px.
    *   Code: public/index.html:36 sets filter buttons to 36px minimum height and 13px text; public/index.html:27 and public/index.html:34 set metadata to 13px.
    *   Priority: Smaller controls and text weaken the specified phone accessibility.
    *   Proposed action: Code change
*   **[Medium] Missing implementation**: Iteration count does not drop at the documented viewport breakpoint, and reduced motion leaves attractors sparsely drawn.
    *   Design: skills/vellum-cut.md:11 requires fewer iterations under 760px and says reduced motion wins.
    *   Code: public/index.html:194 chooses iteration count only by reduced-motion preference, and public/index.html:216 stops after two reduced-motion frames; searching public/index.html for `760` finds no breakpoint.
    *   Priority: Phone rendering does not receive the documented workload reduction and reduced-motion plates can be incomplete.
    *   Proposed action: Code change
*   **[Low] Unexplained deviation**: Gilt is used on navigation, controls and plate artwork as well as the equation.
    *   Design: skills/vellum-cut.md:16 reserves gilt for the equation.
    *   Code: public/index.html:30, public/index.html:37, public/index.html:40 and public/index.html:131 use gilt elsewhere.
    *   Priority: The palette differs from the documented visual rule.
    *   Proposed action: Design correction

## schema/plate.json

*   **[High] Unexplained deviation**: The example for seed `20261004` specifies a Clifford plate with canon parameters, but the stored plate for that seed is de Jong with different parameters.
    *   Design: schema/plate.json:3 and schema/plate.json:5 specify Clifford and -1.4, 1.6, 1.0, 0.7.
    *   Code: plates/2026-10-04.json:3 and plates/2026-10-04.json:5 specify de Jong and -2.033, -0.831, 0.869, 0.945.
    *   Priority: Consumers cannot treat the example as the metadata for the stored work with that seed.
    *   Proposed action: Accept deviation
*   **[Low] Unexplained deviation**: Renderer sidecars include a `score` field absent from the documented example.
    *   Design: schema/plate.json:1 defines the example object through schema/plate.json:13 without `score`.
    *   Code: render.py:91 constructs metadata and render.py:103 adds `score` before writing it at render.py:107.
    *   Priority: Consumers assuming the example exhaustively describes sidecars may overlook a field.
    *   Proposed action: Design correction
