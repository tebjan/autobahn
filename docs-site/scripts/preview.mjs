// Shows the built docs together with the main site at http://127.0.0.1:<port>/autobahn/, as the published site will be.
// Why: the docs use the main site's assets and links, so the docs alone would look broken.
// Usage: node scripts/preview.mjs [port] [folder of the main site]. Only this computer can reach it.
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { extname, join, normalize, resolve } from 'node:path';

const port = Number(process.argv[2] ?? 4391);
const site = resolve(process.argv[3] ?? '../docs');
const docs = resolve('dist');
const types = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml',
  '.json': 'application/json', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml', '.png': 'image/png',
  '.jpg': 'image/jpeg', '.webp': 'image/webp', '.ttf': 'font/ttf', '.woff2': 'font/woff2', '.wasm': 'application/wasm',
};

createServer(async (request, response) => {
  const path = decodeURIComponent(new URL(request.url, 'http://localhost').pathname);
  if (!path.startsWith('/autobahn/')) return response.writeHead(302, { location: '/autobahn/' }).end();
  const inDocs = path.startsWith('/autobahn/docs/');
  const root = inDocs ? docs : site;
  let file = join(root, normalize(path.slice(inDocs ? '/autobahn/docs/'.length : '/autobahn/'.length)));
  try {
    if (!file.startsWith(root)) throw new Error('outside the site');
    if ((await stat(file)).isDirectory()) file = join(file, 'index.html');
    const body = await readFile(file);
    response.writeHead(200, { 'content-type': types[extname(file)] ?? 'application/octet-stream', 'cache-control': 'no-store' }).end(body);
  } catch {
    response.writeHead(404, { 'content-type': 'text/plain' }).end(`Not found: ${path}`);
  }
}).listen(port, '127.0.0.1', () => console.log(`http://127.0.0.1:${port}/autobahn/docs/`));
