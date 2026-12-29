# Prime spectra website, second edition

[Download the ZIP](https://github.com/mikepfrank/prime-research/raw/main/releases/prime-spectra-netlify-v2.zip) · [Packager](../scripts/package_site.py) · [Browser tests](../scripts/test_site.py)

Extract the archive and open `index.html`. All data, fonts, styles and scripts are local. A GitHub link leads to the wider project. The top figure maps the integers in order from the innermost ring outwards. Choose a mark or select an integer in the grid. On a keyboard the arrows move by one or ten, Page Up and Page Down by 100, and Home and End select the two endpoints. The precision slider selects among 19 recorded runs. The chart does not estimate intermediate settings.

The first edition is preserved as `original.html` with all 13 supporting files unchanged. Links ending in `#experiment` on the new home page forward to the original sieve with JavaScript enabled. The second edition adds the other two PDFs, recorded results and a smaller `files/verify-prime-table.zip` for checking the finite calculation and the [715-bit follow-up](../research/note-03/precision-threshold.md). That download includes its own instructions. See the [third note](../research/note-03/README.md) for the mathematical scope of the checks.

## Build locally

Run from the project root using Python 3.12. Only the standard library is needed to package the website.

```sh
python -B scripts/package_site.py
```

The script reads the two editions, the research files and the verification scripts from explicit file lists. It validates the chart inputs, local links and ZIP contents. It writes [the archive](../releases/prime-spectra-netlify-v2.zip) with `index.html` at the root and a preview under `checks/site-v2/`. Open the preview there. This source directory on its own lacks the generated data and the files shared with the first edition. The build neither changes [site/](../site/) nor deploys anything. Fixed entry dates and order make repeated builds comparable with the same compression library.

## Test the package

Use a virtual environment and an installed Chrome or Edge browser. The tests unpack the ZIP into a temporary directory, use an isolated headless browser, and run via both a file URL and a temporary loopback server. The test pages are restricted to local requests.

```sh
python -m pip install playwright
python -B scripts/test_site.py --channel chrome
python -B scripts/test_site.py --channel msedge
node scripts/smoke.js site
```

The two browser commands are alternatives. They compare the original 14 files, all 499 rendered weight formulas and outward-rounded intervals, the nearest alternatives, all 19 settings at 16 widths, local file downloads and the original sieve controls. The Node.js command separately tests all 555 control combinations on the first edition. None of these UI checks proves the analytic error estimates. The [mathematical verifier](../scripts/audit_table.py) is a separate calculation.
