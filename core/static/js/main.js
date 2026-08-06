// main.js
// Conjunto de micro-interacoes movidas por transform + opacity (GPU),
// respeitando prefers-reduced-motion. Nunca esconde conteudo: tudo parte
// visivel e so e revelado quando o observador autoriza.
(function () {
    "use strict";

    var prefersReducedMotion =
        window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    /* ------------------------------------------------------------------
     * Navbar — densifica a superficie apos comecar a rolar.
     * ------------------------------------------------------------------ */
    var nav = document.querySelector(".nav");
    if (nav) {
        var onScrollNav = function () {
            nav.classList.toggle("nav--scrolled", window.scrollY > 16);
        };
        onScrollNav();
        window.addEventListener("scroll", onScrollNav, { passive: true });
    }

    /* ------------------------------------------------------------------
     * Menu off-canvas — overlay clicavel, focus trap, ESC, swipe direita.
     * ------------------------------------------------------------------ */
    var navToggle = document.querySelector(".nav__toggle");
    var navMenu = document.getElementById("nav-menu");
    var navOverlay = document.getElementById("nav-overlay");
    if (navToggle && navMenu) {
        var lastFocused = null;
        var setMenu = function (open) {
            navMenu.classList.toggle("is-open", open);
            navOverlay.classList.toggle("is-open", open);
            navToggle.classList.toggle("is-open", open);
            navToggle.setAttribute("aria-expanded", String(open));
            navToggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
            document.body.classList.toggle("nav-locked", open);

            if (open) {
                lastFocused = document.activeElement;
                var first = navMenu.querySelector("a, button, [tabindex]");
                if (first && first.focus) first.focus();
            } else if (lastFocused && lastFocused.focus) {
                lastFocused.focus();
            }
        };

        navToggle.addEventListener("click", function () {
            setMenu(!navMenu.classList.contains("is-open"));
        });

        if (navOverlay) {
            navOverlay.addEventListener("click", function () { setMenu(false); });
        }

        navMenu.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () { setMenu(false); });
        });

        document.addEventListener("keydown", function (e) {
            if (e.key === "Escape" && navMenu.classList.contains("is-open")) {
                setMenu(false);
                return;
            }
            /* Trava o foco dentro do painel enquanto aberto */
            if (e.key === "Tab" && navMenu.classList.contains("is-open")) {
                var focusables = navMenu.querySelectorAll("a[href], button:not([disabled])");
                if (!focusables.length) return;
                var first = focusables[0];
                var last = focusables[focusables.length - 1];
                if (e.shiftKey && document.activeElement === first) {
                    e.preventDefault();
                    last.focus();
                } else if (!e.shiftKey && document.activeElement === last) {
                    e.preventDefault();
                    first.focus();
                }
            }
        });

        /* Swipe para a direita no painel fecha o menu (opcional) */
        var startX = null;
        navMenu.addEventListener("touchstart", function (e) {
            startX = e.touches[0].clientX;
        }, { passive: true });
        navMenu.addEventListener("touchend", function (e) {
            if (startX === null) return;
            var dx = e.changedTouches[0].clientX - startX;
            if (dx > 70) setMenu(false);
            startX = null;
        }, { passive: true });
    }

    /* ------------------------------------------------------------------
     * Indicador de scroll do hero — some assim que o usuario comeca a rolar.
     * Omitido quando o usuario pede menos movimento.
     * ------------------------------------------------------------------ */
    if (!prefersReducedMotion) {
        var scrollCue = document.querySelector("[data-scroll-cue]");
        if (scrollCue) {
            var hideCue = function () {
                scrollCue.classList.toggle("is-hidden", window.scrollY > 40);
            };
            hideCue();
            window.addEventListener("scroll", hideCue, { passive: true });
        }
    }

    /* ------------------------------------------------------------------
     * Revelacao por scroll — fade + translate, com atraso em cascata.
     * ------------------------------------------------------------------ */
    var revealEls = Array.prototype.slice.call(document.querySelectorAll("[data-reveal]"));

    if (revealEls.length) {
        var inView = function (el) {
            if (el.classList.contains("is-inview")) return;
            el.classList.add("is-inview");
            observer.unobserve(el);
        };

        if (prefersReducedMotion || !("IntersectionObserver" in window)) {
            revealEls.forEach(function (el) { el.classList.add("is-inview"); });
        } else {
            var observer = new IntersectionObserver(
                function (entries) {
                    entries.forEach(function (entry) {
                        if (entry.isIntersecting) inView(entry.target);
                    });
                },
                { rootMargin: "0px 0px -8% 0px", threshold: 0.15 }
            );
            revealEls.forEach(function (el) { observer.observe(el); });
        }
    }

    /* ------------------------------------------------------------------
     * Parallax suave do fundo do hero — o cenario responde levemente ao
     * scroll (transform apenas). Omitido quando o usuario pede menos
     * movimento.
     * ------------------------------------------------------------------ */
    var hero = document.querySelector("[data-hero-parallax]");
    if (!hero || prefersReducedMotion) return;
    var heroBg = hero.previousElementSibling; /* .hero__bg, quando presente */

    var ticking = false;
    var update = function () {
        ticking = false;
        var y = window.scrollY;
        if (y > window.innerHeight) return; // hero fora de cena
        if (heroBg) heroBg.style.transform = "translate3d(0," + y * 0.04 + "px,0)";
    };
    var onScrollPar = function () {
        if (!ticking) { ticking = true;
            window.requestAnimationFrame(update);
        }
    };
    window.addEventListener("scroll", onScrollPar, { passive: true });
})();