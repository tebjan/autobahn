// Gives Markdown tables and commands the main site's own markup, so its styles and its copy button work here too.
// Why: folder paths are longer than a phone is wide, so tables need the site's phone layout; and the site's script
// already adds one copy button per `.code` block, so a second one from the docs theme would clash with it.
// Used by astro.config.mjs as a plugin of the Markdown processor. Rule: writers write plain Markdown.

/** The element children of a node; the text between table tags is only line breaks. */
const elements = (node) => (node?.children ?? []).filter((child) => child.type === 'element');

/** Puts `node` in a `<div>` with the given properties. */
const wrap = (ctx, node, properties) => ctx.wrapNode(node, { type: 'element', tagName: 'div', properties, children: [] });

export const siteMarkup = {
  name: 'site-markup',
  element: [
    {
      filter: ['img'],
      visit(image, ctx) {
        // A single Markdown image keeps its alt text in the plain guides. The website's theme and zoom scripts
        // both need the matching dark image and a button. Public assets already have their full resolution.
        const light = image.properties.src;
        if (!light?.startsWith('/docs/illustrations/') || !light.endsWith('-light.png')) return;
        const dark = light.replace(/-light\.png$/, '-dark.png');
        ctx.setProperty(image, 'data-theme-image', '');
        ctx.setProperty(image, 'data-light', light);
        ctx.setProperty(image, 'data-dark', dark);
        ctx.setProperty(image, 'data-light-full', light);
        ctx.setProperty(image, 'data-dark-full', dark);
        ctx.wrapNode(image, {
          type: 'element',
          tagName: 'button',
          properties: { type: 'button', className: ['shot'], ariaLabel: `Enlarge image. ${image.properties.alt}` },
          children: [],
        });
      },
    },
    {
      filter: ['table'],
      visit(table, ctx) {
        const [head, body] = elements(table);
        const names = elements(elements(head)[0]).map((cell) => ctx.textContent(cell).trim());
        // On a phone a row becomes a block; from three columns on, studio.css prints the column name in front of each cell.
        if (names.length > 2) {
          for (const row of elements(body)) {
            // The first cell names the row and needs no label.
            elements(row).forEach((cell, i) => i > 0 && ctx.setProperty(cell, 'data-label', names[i]));
          }
        }
        wrap(ctx, table, { className: ['table'], tabIndex: 0, role: 'region', ariaLabel: names[0] });
      },
    },
    { filter: ['pre'], visit: (pre, ctx) => wrap(ctx, pre, { className: ['code'] }) },
  ],
};
