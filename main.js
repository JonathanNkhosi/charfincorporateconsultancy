const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

const loader = $('#site-loader');

if (loader) {
  const startedAt = performance.now();
  let isFirstVisit = false;
  try {
    isFirstVisit = !sessionStorage.getItem('charfin-welcomed');
    if (isFirstVisit) sessionStorage.setItem('charfin-welcomed', 'true');
  } catch {}
  loader.classList.toggle('welcome', isFirstVisit);
  const minimumTime = isFirstVisit ? 2200 : 850;
  const loaderStatus = $('.loader-status');
  if (loaderStatus) loaderStatus.textContent = isFirstVisit ? 'Preparing your page' : 'Loading your page';
  let dismissed = false;

  const dismissLoader = () => {
    if (dismissed) return;
    dismissed = true;
    const delay = Math.max(0, minimumTime - (performance.now() - startedAt));

    setTimeout(() => {
      loader.classList.add('is-hidden');
      setTimeout(() => {
        loader.remove();
        window.dispatchEvent(new Event('charfin:loader-hidden'));
      }, 500);
    }, delay);
  };

  if (document.readyState === 'complete') dismissLoader();
  else addEventListener('load', dismissLoader, { once: true });
  setTimeout(dismissLoader, 4000);
}

const head = $('header');
const menu = $('.menu');

addEventListener('scroll', () => {
  if (scrollY > 140) head.classList.add('small');
  else if (scrollY < 20) head.classList.remove('small');
}, { passive: true });

const nav = $('#nav');

const setMenuOpen = (open) => {
  head.classList.toggle('menu-open', open);
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  menu.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  document.body.classList.toggle('menu-open', open);
  if (open) nav.querySelector('a')?.focus();
  else menu.focus();
};

menu.onclick = () => setMenuOpen(menu.getAttribute('aria-expanded') !== 'true');
nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => setMenuOpen(false)));
addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') setMenuOpen(false);
});

if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.filter((entry) => entry.isIntersecting).forEach((entry, index) => {
      entry.target.style.transitionDelay = index * 120 + 'ms';
      entry.target.classList.add('in');
      io.unobserve(entry.target);
    });
  }, { threshold: .12 });

  $$('[data-a]').forEach((element) => io.observe(element));
} else {
  $$('[data-a]').forEach((element) => element.classList.add('in'));
}

const slides = $$('.slide');

if (slides.length) {
  let n = 0;
  let paused = calm;
  let timer;
  let hasStarted = false;
  const dots = $$('.dot');
  const hero = $('.hero');
  const pause = $('.pause');

  const show = (index) => {
    n = (index + slides.length) % slides.length;
    slides.forEach((slide, position) => {
      slide.classList.remove('copy-enter');
      slide.classList.toggle('on', position === n);
    });
    const isInitialSlide = !hasStarted;
    if (isInitialSlide) {
      hasStarted = true;
      hero.classList.add('overlay-launch');
    } else {
      hero.classList.remove('overlay-launch');
      hero.classList.add('overlay-ready');
    }
    void slides[n].offsetWidth;
    slides[n].classList.add('copy-enter');
    if (isInitialSlide) {
      setTimeout(() => {
        hero.classList.remove('overlay-launch');
        hero.classList.add('overlay-ready');
      }, 600);
    }
    dots.forEach((dot, position) => dot.setAttribute('aria-current', position === n));
  };

  const stop = () => clearInterval(timer);
  const play = () => {
    stop();
    if (!paused) timer = setInterval(() => show(n + 1), 7500);
  };

  $$('[data-step]').forEach((button) => {
    button.onclick = () => {
      show(n + +button.dataset.step);
      play();
    };
  });

  dots.forEach((dot, index) => {
    dot.onclick = () => {
      show(index);
      play();
    };
  });

  pause.onclick = () => {
    paused = !paused;
    pause.classList.toggle('is-paused', paused);
    pause.setAttribute('aria-label', paused ? 'Play slideshow' : 'Pause slideshow');
    play();
  };
  pause.classList.toggle('is-paused', paused);
  pause.setAttribute('aria-label', paused ? 'Play slideshow' : 'Pause slideshow');

  hero.onfocusin = stop;
  hero.onfocusout = play;
  const startSlides = () => {
    setTimeout(() => {
      show(0);
      play();
    }, loader ? 700 : 0);
  };
  if (loader && document.body.contains(loader)) {
    window.addEventListener('charfin:loader-hidden', startSlides, { once: true });
  } else {
    startSlides();
  }
}

const form = $('form');

if (form) {
  form.elements.type.value = new URLSearchParams(location.search).get('type') || '';

  form.onsubmit = async (event) => {
    event.preventDefault();
    const out = form.querySelector('[role=status]');
    const data = new FormData(form);
    const { endpoint, email } = form.dataset;

    if (!endpoint) {
      const body = [...data].map(([key, value]) => key + ': ' + value).join('\n');
      out.innerHTML = 'Online sending is not set up yet, so nothing has been sent. ';
      const link = document.createElement('a');
      link.href = `mailto:${email}?subject=${encodeURIComponent(data.get('subject'))}&body=${encodeURIComponent(body)}`;
      link.textContent = 'Open this enquiry in your email app';
      out.append(link);
      return;
    }

    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        body: data,
        headers: { Accept: 'application/json' },
      });
      if (!response.ok) throw 0;
      out.textContent = 'Your enquiry has been sent.';
      form.reset();
    } catch {
      out.textContent = 'Your enquiry was not sent. Please try again or email ' + email + '.';
    }
  };
}
