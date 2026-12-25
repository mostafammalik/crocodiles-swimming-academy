const nav = document.querySelector('.nav');
const burger = document.getElementById('burger');

// English lives in the markup; Arabic in data-ar (data-ar-html when it contains tags).
const texts = [...document.querySelectorAll('[data-ar], [data-ar-html]')]
  .map((el) => ({ el, html: el.hasAttribute('data-ar-html'), en: el.innerHTML }));

function setLang(lang) {
  const ar = lang === 'ar';
  for (const { el, html, en } of texts) {
    if (!ar) el.innerHTML = en;
    else if (html) el.innerHTML = el.dataset.arHtml;
    else el.textContent = el.dataset.ar;
  }
  document.documentElement.lang = lang;
  document.documentElement.dir = ar ? 'rtl' : 'ltr';
  document.getElementById('lang-code').textContent = ar ? 'AR' : 'EN';
  localStorage.setItem('lang', lang);
}

document.getElementById('lang').addEventListener('click', () => {
  setLang(document.documentElement.lang === 'ar' ? 'en' : 'ar');
});

const saved = new URLSearchParams(location.search).get('lang') || localStorage.getItem('lang');
if (saved === 'ar') setLang('ar');

function toggleMenu(open) {
  nav.classList.toggle('open', open);
  burger.setAttribute('aria-expanded', open);
}
burger.addEventListener('click', () => toggleMenu(!nav.classList.contains('open')));
document.getElementById('menu').addEventListener('click', (e) => {
  if (e.target.closest('a')) toggleMenu(false);
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') toggleMenu(false);
});

const onScroll = () => nav.classList.toggle('scrolled', scrollY > 20);
addEventListener('scroll', onScroll, { passive: true });
onScroll();
