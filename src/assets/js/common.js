// Common layout injector and animation controller for NorthLite Solar website

document.addEventListener('DOMContentLoaded', () => {
    // 1. Initialize Navigation Drawer (Mobile)
    initMobileDrawer();

    // 2. Initialize Scroll Reveal Animations
    initScrollReveal();

    // 3. Initialize Fluid Scroll Effects & Progress Bar
    initScrollEffects();

    // 4. Initialize Solar Panel Project Slideshow
    initHeroSlideshow();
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

// Intersection Observer for scroll animated elements
function initScrollReveal() {
    const reveals = document.querySelectorAll('.reveal');
    if (reveals.length === 0) return;

    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                // Unobserve once revealed
                observer.unobserve(entry.target);
            }
        });
    }, {
        root: null,
        threshold: 0.1,
        rootMargin: '0px 0px -40px 0px'
    });

    reveals.forEach(el => {
        revealObserver.observe(el);
    });
}

// Custom fluid scroll effects and flat progress indicator
function initScrollEffects() {
    const header = document.getElementById('site-header');
    const progressBar = document.getElementById('scroll-progress');

    window.addEventListener('scroll', () => {
        // 1. Update Scroll Progress Bar (using scaleX on GPU layer)
        const winScroll = document.documentElement.scrollTop || document.body.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolledPercent = height > 0 ? (winScroll / height) * 100 : 0;
        
        if (progressBar) {
            progressBar.style.transform = `scaleX(${scrolledPercent / 100})`;
        }

        // 2. Shrink/Style Header on Scroll
        if (header) {
            if (window.scrollY > 40) {
                header.classList.add('scrolled');
            } else {
                header.classList.remove('scrolled');
            }
        }
    });

    // Run once at start in case page is loaded scrolled down
    if (header && window.scrollY > 40) {
        header.classList.add('scrolled');
    }
}

// Hero Slideshow Controller (Simplified class cycler)
function initHeroSlideshow() {
    const slideshow = document.getElementById('hero-slideshow');
    if (!slideshow) return;

    const slides = slideshow.querySelectorAll('.hero-slide');
    if (slides.length === 0) return;

    let currentSlide = 0;
    const slideDuration = 6000; // 6 seconds

    function showSlide(index) {
        slides.forEach((slide, i) => {
            if (i === index) {
                slide.classList.remove('opacity-0');
                slide.classList.add('opacity-100', 'active-slide');
            } else {
                slide.classList.remove('opacity-100', 'active-slide');
                slide.classList.add('opacity-0');
            }
        });
    }

    // Init first slide
    showSlide(0);

    // Set interval for slides
    setInterval(() => {
        currentSlide = (currentSlide + 1) % slides.length;
        showSlide(currentSlide);
    }, slideDuration);
}

