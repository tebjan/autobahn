// The documentation site: Markdown files in src/content/docs, rendered to static pages under /docs/.
// Why Starlight: it renders plain Markdown, brings an offline search index and needs no server or outside service.
import { resolve } from 'node:path';
import { defineConfig } from 'astro/config';
import { satteri } from '@astrojs/markdown-satteri';
import starlight from '@astrojs/starlight';
import starlightLlmsTxt from 'starlight-llms-txt';
import { siteMarkup } from './src/site-markup.mjs';

export default defineConfig({
  site: 'https://autolocal.app',
  base: '/docs',
  trailingSlash: 'always',
  // The main site's stylesheet (src/styles/docs.css) comes from the same build as its header (src/shell.ts); taken from
  // two builds, a new header would meet old styles.
  vite: { resolve: { alias: { '@main-site': resolve(process.env.AUTOBAHN_SITE ?? '../docs').replaceAll('\\', '/') } } },
  markdown: { syntaxHighlight: false, processor: satteri({ hastPlugins: [siteMarkup] }) },
  integrations: [
    starlight({
      title: 'Autobahn docs',
      description: 'Documentation for the Autobahn desktop app.',
      favicon: '/favicon.svg',
      credits: false,
      // On a phone the link sign beside every heading always shows; "On this page" already links to each heading.
      markdown: { headingLinks: false },
      customCss: ['./src/styles/docs.css'],
      // Commands use the main site's box and copy button (src/site-markup.mjs).
      expressiveCode: false,
      // The header, footer and theme switch are the main site's own (src/shell.ts), so both always look the same.
      components: {
        Head: './src/components/Head.astro',
        Header: './src/components/Header.astro',
        PageFrame: './src/components/PageFrame.astro',
        TwoColumnContent: './src/components/TwoColumnContent.astro',
        ThemeProvider: './src/components/ThemeProvider.astro',
        MobileTableOfContents: './src/components/Nothing.astro',
        MobileMenuFooter: './src/components/Nothing.astro',
      },
      head: [
        { tag: 'meta', attrs: { property: 'og:image', content: 'https://autolocal.app/assets/social-card.jpg' } },
        { tag: 'meta', attrs: { name: 'theme-color', content: '#f2f1ee' } },
        // The main site's own icons, in its order; its publication check expects exactly these two.
        { tag: 'link', attrs: { rel: 'icon', href: '/assets/favicon-32.png', sizes: '32x32', type: 'image/png' } },
        { tag: 'link', attrs: { rel: 'icon', href: '/assets/favicon.svg', type: 'image/svg+xml' } },
      ],
      // Reading order. A new page is a Markdown file plus one line here.
      sidebar: [
        { label: 'Overview', link: '/' },
        { label: 'What is Autobahn?', link: 'https://autolocal.app/guides/what-is-autobahn/' },
        { slug: 'getting-started' },
        { label: 'Daily work', items: ['chats-and-tasks', 'assistants', 'personal-organization', 'workflows'] },
        { label: 'Tools', items: ['browser-use', 'computer-use', 'interactive-pages', 'reusable-pages'] },
        { label: 'Manage Autobahn', items: ['permissions', 'privacy', 'benchmarks', 'support', 'uninstall'] },
      ],
      plugins: [starlightLlmsTxt({ projectName: 'Autobahn' })],
    }),
  ],
});
