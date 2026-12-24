// The main site's header, footer and picture dialog, read from its generated privacy page when the docs are built.
// Why: one source for navigation, logo, theme switch and legal links. Copying them would let the two sites drift apart.
// The privacy page is used because it marks no menu entry as the current page. Its links already start with /autobahn/.
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

// AUTOBAHN_SITE names another build of the main site, for example one for review; the default is the published folder.
const site = resolve(process.env.AUTOBAHN_SITE ?? '../docs');
const page = readFileSync(resolve(site, 'privacy/index.html'), 'utf-8');

/** One element of that page as HTML. Stops the build when the element is gone, so a broken shell is never published. */
function part(start: string, end: string): string {
  const from = page.indexOf(start);
  const to = page.indexOf(end, from);
  if (from < 0 || to < 0) throw new Error(`The main site's privacy page has no ${start}. Rebuild the main site first.`);
  return page.slice(from, to + end.length);
}

export const header = part('<header class="top">', '</header>');
export const footer = part('<footer class="foot">', '</footer>');
// studio.js expects this dialog on every page.
export const pictureDialog = part('<dialog id="zoom"', '</dialog>');
