/* main.js – RISTA Internship Journal (Dark Edition) */

document.addEventListener("DOMContentLoaded", () => {
  initNav();
  initFadeUp();
  initSmoothScroll();
  initScrollUI();
  initGallery();
});

/* ---- Mobile Nav ---- */
function initNav() {
  const hamburger = document.getElementById("hamburger");
  const mobileMenu = document.getElementById("mobile-menu");
  if (!hamburger || !mobileMenu) return;

  hamburger.addEventListener("click", () => {
    const isOpen = mobileMenu.classList.toggle("open");
    hamburger.setAttribute("aria-expanded", isOpen);
    document.body.style.overflow = isOpen ? "hidden" : "";
  });

  mobileMenu.querySelectorAll("a").forEach(a => {
    a.addEventListener("click", () => {
      mobileMenu.classList.remove("open");
      hamburger.setAttribute("aria-expanded", "false");
      document.body.style.overflow = "";
    });
  });
}

/* ---- Fade-up on scroll ---- */
function initFadeUp() {
  const els = document.querySelectorAll(".fade-up");
  if (!els.length) return;

  setTimeout(() => {
    els.forEach(el => {
      if (isInViewport(el)) el.classList.add("visible");
    });
  }, 60);

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add("visible");
          observer.unobserve(e.target);
        }
      });
    },
    { threshold: 0.08 }
  );

  els.forEach(el => observer.observe(el));
}

function isInViewport(el) {
  const rect = el.getBoundingClientRect();
  return rect.top < window.innerHeight && rect.bottom >= 0;
}

/* ---- Smooth Scroll for anchor links ---- */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener("click", e => {
      const href = a.getAttribute("href");
      if (!href || href === "#") return;
      const target = document.querySelector(href);
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
  });
}

/* ---- Reading Progress Bar & Back-to-Top ---- */
function initScrollUI() {
  const progressBar = document.getElementById("scroll-progress");
  const backToTop = document.getElementById("back-to-top");

  const updateScroll = () => {
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    if (progressBar && docHeight > 0) {
      const pct = Math.min(100, Math.max(0, (scrollTop / docHeight) * 100));
      progressBar.style.width = `${pct}%`;
    }
    if (backToTop) {
      backToTop.classList.toggle("show", scrollTop > 420);
    }
  };

  window.addEventListener("scroll", updateScroll, { passive: true });
  updateScroll();

  if (backToTop) {
    backToTop.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }
}

/* ---- Documentation Gallery Filter & Lightbox ---- */
function initGallery() {
  const filterBtns = document.querySelectorAll(".filter-btn");
  const cards = Array.from(document.querySelectorAll(".gallery-card"));
  const lightbox = document.getElementById("lightbox");
  if (!cards.length || !lightbox) return;

  const lbImg = document.getElementById("lightbox-img");
  const lbTitle = document.getElementById("lightbox-title");
  const lbCaption = document.getElementById("lightbox-caption");
  const lbCounter = document.getElementById("lightbox-counter");
  const lbClose = document.getElementById("lightbox-close");
  const lbPrev = document.getElementById("lightbox-prev");
  const lbNext = document.getElementById("lightbox-next");

  let activeCards = [...cards];
  let currentIndex = 0;

  // Category Filtering
  filterBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      filterBtns.forEach(b => b.classList.remove("active"));
      btn.classList.add("active");

      const filter = btn.dataset.filter;
      cards.forEach(card => {
        const match = filter === "all" || card.dataset.category === filter;
        card.classList.toggle("hidden-item", !match);
        if (match) card.classList.add("visible");
      });
      activeCards = cards.filter(c => !c.classList.contains("hidden-item"));
    });
  });

  // Lightbox rendering
  function openLightbox(card) {
    activeCards = cards.filter(c => !c.classList.contains("hidden-item"));
    currentIndex = activeCards.indexOf(card);
    if (currentIndex < 0) currentIndex = 0;
    renderSlide();
    lightbox.classList.add("open");
    document.body.style.overflow = "hidden";
  }

  function renderSlide() {
    const item = activeCards[currentIndex];
    if (!item) return;
    lbImg.src = item.dataset.src;
    lbImg.alt = item.dataset.title || "";
    lbTitle.textContent = item.dataset.title || "";
    lbCaption.textContent = item.dataset.caption || "";
    lbCounter.textContent = `${currentIndex + 1} / ${activeCards.length}`;
  }

  function closeLightbox() {
    lightbox.classList.remove("open");
    document.body.style.overflow = "";
  }

  function showPrev() {
    if (!activeCards.length) return;
    currentIndex = (currentIndex - 1 + activeCards.length) % activeCards.length;
    renderSlide();
  }

  function showNext() {
    if (!activeCards.length) return;
    currentIndex = (currentIndex + 1) % activeCards.length;
    renderSlide();
  }

  cards.forEach(card => {
    card.addEventListener("click", () => openLightbox(card));
    card.addEventListener("keydown", e => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        openLightbox(card);
      }
    });
  });

  lbClose?.addEventListener("click", closeLightbox);
  lbPrev?.addEventListener("click", showPrev);
  lbNext?.addEventListener("click", showNext);

  lightbox.addEventListener("click", e => {
    if (e.target === lightbox) closeLightbox();
  });

  document.addEventListener("keydown", e => {
    if (!lightbox.classList.contains("open")) return;
    if (e.key === "Escape") closeLightbox();
    if (e.key === "ArrowLeft") showPrev();
    if (e.key === "ArrowRight") showNext();
  });
}
