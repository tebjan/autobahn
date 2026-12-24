// Behaviour shared by every page: the phone menu, app pictures behind named choices, full-size pictures, copy buttons.
// All text and pictures are already in the page, so it reads completely without this file.

const root = document.documentElement;
const get = (id) => document.getElementById(id);

// Named choices show their own picture and caption. One set per `data-viewer`.
document.addEventListener('click', (event) => {
  const choice = event.target.closest('[data-show]');
  if (choice) show(choice.closest('[data-viewer]'), choice.dataset.show);
});
function show(viewer, name) {
  for (const button of viewer.querySelectorAll('[data-show]')) button.setAttribute('aria-pressed', String(button.dataset.show === name));
  for (const part of viewer.querySelectorAll('[data-view]')) part.hidden = part.dataset.view !== name;
}

// Phone menu: Escape, a click outside or leaving it with the keyboard closes it.
const menu = get('menu');
const nav = get('nav');
function showMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('open', open);
}
menu.addEventListener('click', (event) => {
  const opening = !nav.classList.contains('open');
  showMenu(opening);
  if (opening && !event.detail) nav.querySelector('a').focus();
});
document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape' || !nav.classList.contains('open')) return;
  showMenu(false);
  menu.focus();
});
for (const kind of ['click', 'focusin']) {
  document.addEventListener(kind, (event) => {
    if (!menu.contains(event.target) && !nav.contains(event.target)) showMenu(false);
  });
}

// Full-size app picture, loaded only when someone opens it.
const dialog = get('zoom');
const box = get('expanded');
const large = get('enlarged');
function scale(zoomed) {
  box.dataset.zoom = zoomed ? 'yes' : 'no';
  get('fit').textContent = zoomed ? 'Fit to window' : 'Zoom in';
}
document.addEventListener('click', (event) => {
  const picture = event.target.closest('.shot');
  if (!picture || document.body.classList.contains('editing')) return;
  const image = picture.querySelector('img');
  large.src = image.dataset[root.dataset.theme + 'Full'];
  large.alt = image.alt;
  large.width = image.width;
  large.height = image.height;
  scale(false);
  dialog.showModal();
});
get('fit').addEventListener('click', () => scale(box.dataset.zoom !== 'yes'));
large.addEventListener('click', () => scale(box.dataset.zoom !== 'yes'));
get('close-zoom').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', (event) => {
  if (event.target === dialog) dialog.close();
});

// The contact address stands reversed in the page so mail collectors cannot read it. The first pointer, focus or click
// turns it into a normal mail link that can also be copied; without this file it is still shown correctly by studio.css.
for (const link of document.querySelectorAll('.mail')) {
  const reveal = () => {
    const address = [link.dataset.user, link.dataset.domain].map((part) => [...part].reverse().join('')).join('@');
    link.href = `mailto:${address}`;
    link.textContent = address;
    link.removeAttribute('aria-label');
  };
  for (const kind of ['mouseenter', 'focus', 'click']) link.addEventListener(kind, reveal, { once: true });
}

// Commands and instructions can be copied in one click.
for (const block of document.querySelectorAll('.code')) {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'copy';
  button.textContent = 'Copy';
  block.append(button);
}
document.addEventListener('click', async (event) => {
  const button = event.target.closest('.copy');
  if (!button) return;
  await navigator.clipboard.writeText(button.parentElement.querySelector('code').textContent);
  button.textContent = 'Copied';
  setTimeout(() => { button.textContent = 'Copy'; }, 1800);
});
