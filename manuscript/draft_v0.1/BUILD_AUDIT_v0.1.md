# First LaTeX compilation — manuscript v0.1
Date: 3 December 2026
Pinned original source commit: d46e7ce6ac4b7f2278d48ff99b929e6339582cf8.
Verified all 11 Git blob SHA-1 identifiers (main.tex, references.bib, nine section files) against retrieved bytes before compilation. The container could not resolve raw.githubusercontent.com; a connected private project Drive source snapshot was used as transport. It contains manuscript sources only, no PISA microdata, and is retained in outputs for traceability. 
## Build
From manuscript/draft_v0.1:
```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```
Environment: XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian), Biber 2.20, Latexmk 4.86. Initial run failed to resolve Latin Modern Roman by system font name. A fallback to installed Latin Modern Roman OTF filenames succeeded. The first successful build had three overfull boxes. Added xurl and 2em emergency stretch; final successful build has zero overfull boxes, one minor underfull box (badness 1142), no final missing-character, undefined reference or citation warnings, and no Biber warnings/errors. All substantive manuscript section text and bibliography entries unchanged; preamble changes only. The font fallback, xurl and emergency stretch are committed here.
## PDF verification
Delivered PDF: Morocco_Education_Research_Manuscript_v0.1.pdf, SHA256 6cd52deec2ce2b6082f75df78e3cd571274370eeef66264e4c444231c32bee77. 28 A4 pages, text present on every page, 249 link annotations, 39 outline entries, no replacement characters in extracted text. Initial 28-page raster overview and final key-page render reviewed, including title, tables, equations, discussion and bibliography. No evident clipped tables or overlaps. The PDF is delivered in chat, not added to Git history; checksum refers to the delivered snapshot, not a promise of bit-identical future builds. 
## Remaining work
R01 first build completed. Scientific/archival citation-content checks, missing-code and survey-method validation, targeted robustness, planned figures, editorial revision, independent specialist review and final release remain outstanding. A successful typeset build does not validate the results. No new regressions, empirical outputs or protocol changes.
