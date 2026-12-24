/*
 * Theme selector adapted from TickerTray ui/kit.js, commit 789405d.
 * Copyright Tebjan Halm, Apache-2.0
 * https://github.com/tebjan/TickerTray
 * https://www.apache.org/licenses/LICENSE-2.0
 * Sun, monitor and moon icons from Lucide, ISC license.
 * https://github.com/lucide-icons/lucide/blob/main/LICENSE
 */
(() => {
  const root = document.documentElement;
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  const key = 'kit-theme';
  const valid = value => ['light', 'system', 'dark'].includes(value);
  const fallback = root.dataset.defaultTheme === 'light' ? 'light' : 'system';
  let preference = fallback;
  try {
    const saved = localStorage.getItem(key);
    if (valid(saved)) preference = saved;
  } catch { /* Storage may be unavailable. */ }

  function apply() {
    const theme = preference === 'system' ? (system.matches ? 'dark' : 'light') : preference;
    root.dataset.theme = theme;
    const background = getComputedStyle(root).backgroundColor;
    if (background !== 'rgba(0, 0, 0, 0)') {
      document.querySelectorAll('meta[name="theme-color"]').forEach(meta => { meta.content = background; });
    }
    document.querySelectorAll('[data-theme-logo], [data-theme-image]').forEach(image => {
      if (image.getAttribute('src') !== image.dataset[theme]) image.src = image.dataset[theme];
      const set = image.dataset[theme + 'Set'];
      if (set && image.getAttribute('srcset') !== set) image.srcset = set;
    });
    document.querySelectorAll('[data-theme-pref]').forEach(button => {
      button.setAttribute('aria-pressed', String(button.dataset.themePref === preference));
    });
  }

  apply();
  document.addEventListener('autobahn:navigate', apply);
  system.addEventListener('change', () => {
    if (preference === 'system') apply();
  });
  window.addEventListener('storage', event => {
    if (event.key !== key && event.key !== null) return;
    preference = valid(event.newValue) ? event.newValue : fallback;
    apply();
  });

  document.addEventListener('DOMContentLoaded', () => {
    const icons = {
      light: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
      system: '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8M12 17v4"/>',
      dark: '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    };
    document.querySelectorAll('[data-kit-theme-select]').forEach(group => {
      group.classList.add('seg', 'seg--compact');
      group.setAttribute('role', 'group');
      group.setAttribute('aria-label', 'Theme');
      for (const value of ['light', 'system', 'dark']) {
        const button = document.createElement('button');
        button.type = 'button';
        button.dataset.themePref = value;
        const label = value[0].toUpperCase() + value.slice(1);
        button.setAttribute('aria-label', label);
        button.title = label;
        button.innerHTML = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + icons[value] + '</svg>';
        button.addEventListener('click', () => {
          preference = value;
          try { localStorage.setItem(key, value); } catch { /* Keep the current choice. */ }
          apply();
        });
        group.append(button);
      }
    });
    apply();
  });
})();
