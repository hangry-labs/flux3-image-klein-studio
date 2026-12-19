const grid = document.querySelector('#gallery-grid');
const status = document.querySelector('#gallery-status');
const dialog = document.querySelector('#image-dialog');
const preview = document.querySelector('#dialog-image');
const download = document.querySelector('#dialog-download');
const promptText = document.querySelector('#dialog-prompt');
const promptStatus = document.querySelector('#prompt-status');
const galleryUrl = new URL('./gallery/', import.meta.url);
let renders = [];

function showImage(render) {
  const url = new URL(render.file, galleryUrl);
  preview.src = url.href;
  preview.alt = render.alt;
  download.href = url.href;
  download.download = render.file;
  dialog.querySelector('#dialog-title').textContent = render.title;
  dialog.querySelector('#dialog-settings').textContent =
    `${render.width} × ${render.height} · ${render.steps} steps · Seed ${render.seed} · ${render.backend} · VAE tiling ${render.vae_tiling ? 'on' : 'off'}`;
  promptText.textContent = render.prompt;
  promptStatus.textContent = '';
  dialog.showModal();
}

function galleryCard(render) {
  const button = document.createElement('button');
  button.className = 'gallery-card';
  button.type = 'button';
  const img = document.createElement('img');
  img.src = new URL(render.thumbnail, galleryUrl).href;
  img.alt = '';
  img.loading = 'lazy';
  img.decoding = 'async';
  img.width = render.thumb_width;
  img.height = render.thumb_height;
  const row = document.createElement('span');
  const title = document.createElement('strong');
  title.textContent = render.title;
  const size = document.createElement('small');
  size.textContent = `${render.width} × ${render.height}`;
  row.append(title, size);
  button.append(img, row);
  button.addEventListener('click', () => showImage(render));
  return button;
}

function showGallery(filter) {
  const visible = filter === 'All' ? renders : renders.filter(render => render.category === filter);
  grid.replaceChildren(...visible.map(galleryCard));
  if (visible.length === 0) status.textContent = 'No examples in this category.';
  else status.textContent = '';
}

for (const filter of document.querySelectorAll('[data-filter]')) {
  filter.addEventListener('click', () => {
    for (const item of document.querySelectorAll('[data-filter]')) {
      item.setAttribute('aria-pressed', String(item === filter));
    }
    showGallery(filter.dataset.filter);
  });
}
try {
  const response = await fetch(new URL('manifest.json', galleryUrl));
  if (!response.ok) throw new Error(`Gallery returned HTTP ${response.status}`);
  renders = await response.json();
  showGallery(document.querySelector('[data-filter][aria-pressed="true"]').dataset.filter);
} catch {
  status.textContent = 'The gallery could not load. Please reload to try again.';
}

async function copyText(text, feedback) {
  try {
    await navigator.clipboard.writeText(text);
    feedback.textContent = 'Copied.';
  } catch {
    feedback.textContent = 'Select the text to copy it manually.';
  }
}
document.querySelector('#copy-prompt').addEventListener('click', () => {
  copyText(promptText.textContent, promptStatus);
});
document.querySelector('#copy-command').addEventListener('click', () => {
  copyText(document.querySelector('#docker-command').textContent, document.querySelector('#copy-status'));
});
dialog.addEventListener('click', event => {
  if (event.target === dialog) dialog.close();
});

const shots = {
  generate: ['studio-generate.webp', 'Studio Generate tab with the prompt, canvas and seed settings beside an image result'],
  system: ['studio-system.webp', 'Studio System tab showing the backend selector, VAE tiling and GPU monitor'],
};
const screenshot = document.querySelector('#studio-shot');
for (const button of document.querySelectorAll('[data-shot]')) {
  button.addEventListener('click', () => {
    const [file, alt] = shots[button.dataset.shot];
    screenshot.src = new URL(`./media/${file}`, import.meta.url).href;
    screenshot.alt = alt;
    document.querySelector('#shot-link').href = screenshot.src;
    for (const item of document.querySelectorAll('[data-shot]')) {
      item.setAttribute('aria-pressed', String(item === button));
    }
  });
}

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('reveal');
      observer.unobserve(entry.target);
    }
  }, { threshold: 0.06 });
  for (const item of document.querySelectorAll('.section-heading, .memory-panel')) observer.observe(item);
}
