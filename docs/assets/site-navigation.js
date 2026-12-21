(() => {
  const content = document.getElementById('page-content');
  const navigation = document.getElementById('page-navigation');
  const header = document.querySelector('.site-header nav');
  if (!content || !navigation || !header || !window.fetch || !history.pushState) return;

  const route = url => url.pathname + url.search;
  let displayedRoute = route(new URL(location.href));
  let pending;
  let scrollTimer;
  history.scrollRestoration = 'manual';

  function rememberScroll() {
    if (pending || route(new URL(location.href)) !== displayedRoute) return;
    history.replaceState({ ...history.state, autobahnScroll: [scrollX, scrollY] }, '', location.href);
  }

  function activeLinks(current, incoming) {
    if (!current || !incoming) return;
    const active = new Set([...incoming.querySelectorAll('a[aria-current]')].map(a => a.getAttribute('href')));
    current.querySelectorAll('a').forEach(anchor => {
      if (active.has(anchor.getAttribute('href'))) anchor.setAttribute('aria-current', 'page');
      else anchor.removeAttribute('aria-current');
    });
  }

  function updateNavigation(incoming) {
    const currentTopics = navigation.querySelector('.section-nav');
    const nextTopics = incoming.querySelector('.section-nav');
    if (!currentTopics || !nextTopics) {
      if (navigation.innerHTML !== incoming.innerHTML) navigation.replaceChildren(...incoming.childNodes);
      return;
    }
    // All Performance pages share the same topics; keep the actual controls mounted.
    activeLinks(currentTopics, nextTopics);
    const currentTrail = navigation.querySelector('.breadcrumbs');
    const nextTrail = incoming.querySelector('.breadcrumbs');
    if (currentTrail && nextTrail && currentTrail.innerHTML !== nextTrail.innerHTML) {
      currentTrail.replaceChildren(...nextTrail.childNodes);
    }
  }

  function position(url, saved) {
    if (saved) window.scrollTo(...saved);
    else if (url.hash) {
      const target = document.getElementById(decodeURIComponent(url.hash.slice(1)));
      if (target) target.scrollIntoView();
      else window.scrollTo(0, 0);
    } else window.scrollTo(0, 0);
  }

  async function navigate(url, { pop = false, saved } = {}) {
    if (!pop) rememberScroll();
    pending?.abort();
    const controller = new AbortController();
    pending = controller;
    content.setAttribute('aria-busy', 'true');
    try {
      const response = await fetch(url.href, { signal: controller.signal, credentials: 'same-origin' });
      if (!response.ok) throw new Error('Page unavailable');
      const incoming = new DOMParser().parseFromString(await response.text(), 'text/html');
      const nextContent = incoming.getElementById('page-content');
      const nextNavigation = incoming.getElementById('page-navigation');
      const nextHeader = incoming.querySelector('.site-header nav');
      if (!nextContent || !nextNavigation || !nextHeader) throw new Error('Page layout unavailable');
      if (controller.signal.aborted) return;

      if (!pop) history.pushState({ autobahnScroll: [0, 0] }, '', url.href);
      displayedRoute = route(url);
      activeLinks(header, nextHeader);
      updateNavigation(nextNavigation);
      const theme = document.documentElement.dataset.theme;
      nextContent.querySelectorAll('[data-theme-image]').forEach(image => {
        if (image.dataset[theme]) image.src = image.dataset[theme];
      });
      content.replaceChildren(...nextContent.childNodes);
      document.title = incoming.title;
      const metadata = 'meta[name="description"], link[rel="canonical"], meta[property^="og:"], meta[name^="twitter:"], script[type="application/ld+json"]';
      document.head.querySelectorAll(metadata).forEach(element => element.remove());
      incoming.head.querySelectorAll(metadata).forEach(element => document.head.append(element));
      document.dispatchEvent(new Event('autobahn:navigate'));
      const heading = content.querySelector('h1');
      if (heading) {
        heading.tabIndex = -1;
        heading.focus({ preventScroll: true });
      }
      position(url, saved);
    } catch (error) {
      if (!controller.signal.aborted) location.assign(url.href);
    } finally {
      if (pending === controller) {
        pending = undefined;
        content.removeAttribute('aria-busy');
        rememberScroll();
      }
    }
  }

  document.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const anchor = event.target instanceof Element && event.target.closest('a[href]');
    if (!anchor || anchor.hasAttribute('download') || (anchor.target && anchor.target !== '_self')) return;
    const url = new URL(anchor.href);
    if (url.origin !== location.origin || !url.pathname.startsWith('/autobahn/') || !url.pathname.endsWith('/')) return;
    const samePage = route(url) === displayedRoute && route(new URL(location.href)) === displayedRoute;
    if (samePage && url.hash) return;
    event.preventDefault();
    if (samePage) {
      pending?.abort();
      window.scrollTo(0, 0);
    } else navigate(url);
  });

  window.addEventListener('scroll', () => {
    clearTimeout(scrollTimer);
    scrollTimer = setTimeout(rememberScroll, 160);
  }, { passive: true });
  window.addEventListener('popstate', event => {
    const url = new URL(location.href);
    if (route(url) === displayedRoute) {
      pending?.abort();
      position(url, event.state?.autobahnScroll);
    } else navigate(url, { pop: true, saved: event.state?.autobahnScroll });
  });
  rememberScroll();
})();
