// Common site behaviour for NorthLite Solar: mobile drawer, scroll reveal, header state

document.addEventListener('DOMContentLoaded', () => {
    // Reveal first: if anything below throws, content still gets shown.
    initScrollReveal();
    initMobileDrawer();
    initHeaderState();
});

// Controls the mobile drawer behavior
function initMobileDrawer() {
    const openBtn = document.getElementById('mobile-menu-btn') || document.getElementById('drawer-open-btn');
    const closeBtn = document.getElementById('close-drawer-btn') || document.getElementById('drawer-close-btn');
    const drawer = document.getElementById('mobile-drawer') || document.getElementById('nav-drawer');

    if (!openBtn || !drawer) return;

    function openDrawer() {
        drawer.classList.add('is-open');
        openBtn.setAttribute('aria-expanded', 'true');
        document.body.classList.add('overflow-hidden');
    }

    function closeDrawer() {
        drawer.classList.remove('is-open');
        openBtn.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('overflow-hidden');
    }

    openBtn.setAttribute('aria-expanded', 'false');
    openBtn.setAttribute('aria-controls', drawer.id);
    openBtn.addEventListener('click', openDrawer);
    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);

    drawer.addEventListener('click', (event) => {
        if (event.target === drawer) closeDrawer();
    });

    drawer.querySelectorAll('a').forEach((link) => {
        link.addEventListener('click', closeDrawer);
    });
}

// Scroll reveal: elements fade up once as they enter; items entering together stagger slightly.
function initScrollReveal() {
    const reveals = document.querySelectorAll('.reveal');
    // Loaded late (the CSS failsafe may already have shown content) or no IO support: just show everything.
    if (performance.now() > 2500 || !('IntersectionObserver' in window)) {
        reveals.forEach((el) => el.classList.remove('reveal'));
        return;
    }

    const observer = new IntersectionObserver((entries) => {
        let i = 0;
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            const el = entry.target;
            const delay = Math.min(i++ * 65, 250);
            el.style.setProperty('--nl-delay', delay + 'ms');
            el.classList.add('is-visible');
            observer.unobserve(el);
            // Done revealing: drop .reveal so the element's own transitions (hover lift etc.) apply again.
            setTimeout(() => {
                el.classList.remove('reveal');
                el.style.removeProperty('--nl-delay');
            }, delay + 700);
        });
    // ponytail: threshold 0 + bottom margin instead of a ratio, so very tall blocks on phones still trigger.
    }, { threshold: 0, rootMargin: '0px 0px -10% 0px' });

    reveals.forEach((el) => observer.observe(el));
    document.documentElement.classList.add('nl-motion'); // disarms the CSS failsafe
}

// Header gets a soft shadow once the page has scrolled a little
function initHeaderState() {
    const header = document.getElementById('main-header');
    if (!header) return;
    const update = () => header.classList.toggle('is-scrolled', window.scrollY > 8);
    window.addEventListener('scroll', update, { passive: true });
    update();
}
