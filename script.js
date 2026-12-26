const nav = document.querySelector('.nav');
const burger = document.getElementById('burger');

// Arabic is its own page (ar/), built by build.py. Keep old ?lang=ar links working.
if (new URLSearchParams(location.search).get('lang') === 'ar' && document.documentElement.lang !== 'ar') {
  location.replace('ar/' + location.hash);
}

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
