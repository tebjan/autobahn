# Autobahn public website

The website is built by `site/build.py` from the data in `site/`; `docs/` is generated, never edited by hand. The slogans and fixed copy are used exactly as approved. Use the logo and brand assets unchanged.

The website is for everyone. Describe the app in plain language. Autobahn handles hardware detection, model selection, setup and updates. Give the visitor one clear action to get Autobahn and direct access to GitHub. Publish reviewed, human-readable benchmark results.

Before publishing a change, run `python site/build.py`, check the pages on desktop and phone sizes in light and dark, and fix every inset, alignment, overflow and navigation shift. Reuse the shared `page()` shell, row styles, metric summaries, navigation and theme assets across pages. Commit approved public material only. The repository owner approves every push and publication.
