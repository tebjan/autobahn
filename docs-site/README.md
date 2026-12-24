# Autobahn documentation site

This folder holds the documentation pages of Autobahn. They are Markdown files in `src/content/docs`, built with Astro Starlight.

## Preview

In this folder:

```sh
npm ci
npm run dev
```

To see the pages together with the main site, build them and start the preview script:

```sh
npm run build
node scripts/preview.mjs
```

The script prints the local address to open.

## Add a page

1. Add a Markdown file to `src/content/docs` with `title` and `description` at the top.
2. Add its name to `sidebar` in `astro.config.mjs`.

## Header and footer

The header and footer come from the main site's build. Change them there, so both sites look the same.
