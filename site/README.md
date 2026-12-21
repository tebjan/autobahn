# Autobahn website

The public website is generated into `docs/` from this folder. Run `python site/build.py` with Python 3.12 or newer from the repository root, with `AUTOBAHN_WEBSITE_DATA_DIR` set to the required input directory. The static pages, assets and sitemap are checked into the repository so publication needs no dependency installation or build.

Regenerate the 1200×630 Open Graph PNG and optimized JPEG, plus the PNG icons, with `python site/social_card.py` (Pillow and PyMuPDF), then rebuild the website to refresh the image URL in social metadata. The generator uses the existing office photograph, wordmark, primary icon and bundled typeface.

Build from reviewed aggregate evidence. The generated static pages present human-readable hardware and model directories and quality and speed comparisons. Raw JSON and CSV, individual run details and detailed receipts remain private. Keep private engine builds, hostnames, file paths, prompts and unreleased product information out of this repository. Regenerate the site when approved aggregate evidence or releases change. Publication requires no data downloads.

Pages uses the `Publish website` workflow with the dedicated self-hosted Windows runner label `autobahn-pages`. Push and deployment require explicit owner approval. The repository owner starts publication manually from the main branch. A deployment uploads only `docs/`.
