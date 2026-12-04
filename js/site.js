/* ==========================================================================
   Jaguaracambé — comportamentos do site
   menu · imagens faltantes · animação de entrada · carrossel · ampliar fotos · copiar Pix
   ========================================================================== */
(function () {
  "use strict";

  var doc = document;
  var root = doc.documentElement;
  var T = window.JACB_T || { menu_open: "Abrir menu", menu_close: "Fechar menu", lb_label: "Foto ampliada", lb_close: "Fechar", lb_prev: "Foto anterior", lb_next: "Próxima foto", zoom: "Ampliar foto", copied: "Chave Pix copiada!", copy_manual: "Copie manualmente: " };
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };

  /* ======================================================================
     1) Imagens: aceita .jpg/.png/.webp... e avisa quando o arquivo não existe
     ====================================================================== */
  var EXTS = ["jpg", "png", "webp", "jpeg", "svg", "gif", "JPG", "PNG", "GIF"];
  var missing = [];

  function giveUp(img) {
    var base = img.getAttribute("data-base") || "";
    if (img.hasAttribute("data-optional") && !img.hasAttribute("data-keep")) {
      var item = img.closest("[data-item]") || img;
      var car = item.closest("[data-carousel]");
      var box = item.closest("[data-empty-hide]");
      item.remove();
      if (box && !box.querySelector("img")) box.hidden = true;
      if (car) car.dispatchEvent(new Event("carousel:update"));
      return;
    }
    if (img.hasAttribute("data-text-fallback")) {
      var span = doc.createElement("span");
      span.className = "logo-text";
      span.textContent = img.getAttribute("alt") || "";
      img.replaceWith(span);
      return;
    }
    var media = img.closest(".media");
    missing.push(base + ".jpg");
    if (media) {
      media.classList.add("is-missing");
      media.setAttribute("data-missing", base + ".jpg");
      media.removeAttribute("data-zoomable");
    } else {
      img.style.visibility = "hidden";
    }
  }

  function imgErr(img) {
    if (img.__done) return;
    var src = img.getAttribute("src") || "";
    var m = src.match(/^(.*)\.([A-Za-z0-9]+)$/);
    if (!m) { img.__done = true; return giveUp(img); }
    var base = img.getAttribute("data-base") || m[1];
    img.setAttribute("data-base", base);
    var tried = (img.getAttribute("data-tried") || "").split(",").filter(Boolean);
    if (tried.indexOf(m[2]) < 0) tried.push(m[2]);
    img.setAttribute("data-tried", tried.join(","));
    var next = EXTS.filter(function (e) { return tried.indexOf(e) < 0; })[0];
    if (next) img.src = base + "." + next;
    else { img.__done = true; giveUp(img); }
  }

  function imgOk(img) {
    var media = img.closest(".media");
    if (media) media.classList.add("is-loaded");
  }

  // vídeos: se o arquivo não existir, mostra o aviso
  $$("[data-video] source").forEach(function (src) {
    var box = src.closest("[data-video]"), v = src.parentNode;
    src.addEventListener("error", function () { box.classList.add("is-missing"); });
    if (v.networkState === 3) box.classList.add("is-missing");
  });

  window.JACB = window.JACB || {};
  window.JACB.imgError = imgErr;
  window.JACB.imgOk = imgOk;
  window.JACB.missing = missing;

  // processa o que já falhou/carregou antes deste script rodar
  (window.__imgq || []).forEach(function (a) { a[0] === "e" ? imgErr(a[1]) : imgOk(a[1]); });
  window.__imgq = { push: function (a) { a[0] === "e" ? imgErr(a[1]) : imgOk(a[1]); } };
  $$("img").forEach(function (img) {
    if (img.complete && img.naturalWidth > 0) imgOk(img);
  });

  /* ======================================================================
     2) Cabeçalho: sombra ao rolar + menu (desktop com submenus, mobile em gaveta)
     ====================================================================== */
  var header = $("#site-header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-stuck", window.scrollY > 8); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    var toggle = $(".nav-toggle", header);
    var nav = $("#site-nav", header);
    var subs = $$(".has-sub", header);

    var closeSubs = function (except) {
      subs.forEach(function (li) {
        if (li === except) return;
        li.classList.remove("open");
        $("button", li).setAttribute("aria-expanded", "false");
      });
    };
    var setMenu = function (open) {
      nav.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? T.menu_close : T.menu_open);
      root.classList.toggle("nav-open", open);
      if (!open) closeSubs();
    };
    var isMobile = function () { return window.matchMedia("(max-width: 899.98px)").matches; };

    toggle.addEventListener("click", function () { setMenu(!nav.classList.contains("is-open")); });

    subs.forEach(function (li) {
      var btn = $("button", li);
      btn.addEventListener("click", function (e) {
        e.stopPropagation();
        var willOpen = !li.classList.contains("open");
        closeSubs(li);
        li.classList.toggle("open", willOpen);
        btn.setAttribute("aria-expanded", String(willOpen));
      });
    });

    // fecha ao clicar num link, fora do menu, ou apertar Esc
    header.addEventListener("click", function (e) {
      if (e.target.closest("a") && isMobile()) setMenu(false);
      if (e.target.closest("a")) closeSubs();
    });
    doc.addEventListener("click", function (e) {
      if (!header.contains(e.target)) { closeSubs(); if (isMobile()) setMenu(false); }
    });
    doc.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      var openLi = subs.filter(function (li) { return li.classList.contains("open"); })[0];
      closeSubs();
      if (openLi) $("button", openLi).focus();
      if (nav.classList.contains("is-open")) { setMenu(false); toggle.focus(); }
    });
    // Tab para fora do submenu fecha
    header.addEventListener("focusout", function (e) {
      if (!e.relatedTarget || header.contains(e.relatedTarget)) {
        var li = e.target.closest && e.target.closest(".has-sub");
        if (li && e.relatedTarget && !li.contains(e.relatedTarget)) {
          li.classList.remove("open");
          $("button", li).setAttribute("aria-expanded", "false");
        }
      }
    });
    // ao mudar o tamanho da janela, volta ao estado limpo
    var lastMobile = isMobile();
    var resizeTimer;
    window.addEventListener("resize", function () {
      // durante o redimensionamento, desliga as animações do menu para não "piscar"
      root.classList.add("is-resizing");
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () { root.classList.remove("is-resizing"); }, 200);
      var m = isMobile();
      if (m !== lastMobile) { lastMobile = m; setMenu(false); closeSubs(); }
    });
  }

  /* ======================================================================
     3) Animação de entrada suave (respeita "reduzir movimento")
     ====================================================================== */
  var reveals = $$(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    root.classList.add("js");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* ======================================================================
     4) Carrossel de fotos (equipe): botões, setas do teclado, arrastar e deslizar
     ====================================================================== */
  $$("[data-carousel]").forEach(function (box) {
    var track = $(".carousel__track", box);
    var prev = $("[data-prev]", box);
    var next = $("[data-next]", box);
    if (!track) return;

    var step = function () {
      var item = $(".carousel__item", track);
      var w = item ? item.getBoundingClientRect().width + 16 : 260;
      return Math.max(w, Math.floor(track.clientWidth / w) * w - w) || w;
    };
    var update = function () {
      var max = track.scrollWidth - track.clientWidth - 2;
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = track.scrollLeft >= max;
      box.classList.toggle("is-static", track.scrollWidth <= track.clientWidth + 2);
    };
    if (prev) prev.addEventListener("click", function () { track.scrollBy({ left: -step(), behavior: "smooth" }); });
    if (next) next.addEventListener("click", function () { track.scrollBy({ left: step(), behavior: "smooth" }); });
    track.addEventListener("scroll", update, { passive: true });
    box.addEventListener("carousel:update", update);
    window.addEventListener("resize", update);
    if ("ResizeObserver" in window) new ResizeObserver(update).observe(track);
    track.addEventListener("load", update, true);
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); track.scrollBy({ left: step(), behavior: "smooth" }); }
      if (e.key === "ArrowLeft") { e.preventDefault(); track.scrollBy({ left: -step(), behavior: "smooth" }); }
    });

    // arrastar com o mouse (toque já funciona nativamente)
    var down = false, startX = 0, startLeft = 0, moved = false;
    track.addEventListener("pointerdown", function (e) {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      down = true; moved = false; startX = e.clientX; startLeft = track.scrollLeft;
    });
    window.addEventListener("pointermove", function (e) {
      if (!down) return;
      var dx = e.clientX - startX;
      if (Math.abs(dx) > 4) { moved = true; track.classList.add("is-dragging"); }
      if (moved) track.scrollLeft = startLeft - dx;
    });
    window.addEventListener("pointerup", function () {
      if (!down) return;
      down = false;
      track.classList.remove("is-dragging");
      if (moved) track.scrollTo({ left: Math.min(Math.round(track.scrollLeft / step()) * step(), track.scrollWidth - track.clientWidth), behavior: "smooth" });
    });
    track.addEventListener("click", function (e) { if (moved) { e.stopPropagation(); e.preventDefault(); moved = false; } }, true);

    update();
  });

  /* ======================================================================
     5) Ampliar fotos (lightbox) — setas, teclado, deslizar no celular
     ====================================================================== */
  var lb, lbImg, lbCap, lbCount, list = [], idx = 0, lastFocus = null;

  function buildLightbox() {
    lb = doc.createElement("div");
    lb.className = "lightbox";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", T.lb_label);
    lb.innerHTML =
      '<span class="lightbox__count" aria-live="polite"></span>' +
      '<button type="button" class="lightbox__btn lightbox__close" aria-label="' + T.lb_close + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg></button>' +
      '<button type="button" class="lightbox__btn lightbox__prev" aria-label="' + T.lb_prev + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>' +
      '<img class="lightbox__img" alt="">' +
      '<button type="button" class="lightbox__btn lightbox__next" aria-label="' + T.lb_next + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>' +
      '<div class="lightbox__cap"></div>';
    doc.body.appendChild(lb);
    lbImg = $(".lightbox__img", lb);
    lbCap = $(".lightbox__cap", lb);
    lbCount = $(".lightbox__count", lb);

    $(".lightbox__close", lb).addEventListener("click", closeLb);
    $(".lightbox__prev", lb).addEventListener("click", function () { go(-1); });
    $(".lightbox__next", lb).addEventListener("click", function () { go(1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLb(); });

    var sx = 0, sy = 0;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) go(dx < 0 ? 1 : -1);
    }, { passive: true });
  }

  function show() {
    var img = list[idx];
    lbImg.src = img.currentSrc || img.src;
    lbImg.alt = img.alt || "";
    var fig = img.closest("figure");
    var cap = fig && $("figcaption", fig);
    lbCap.textContent = cap ? cap.textContent : (img.alt || "");
    lbCount.textContent = (idx + 1) + " / " + list.length;
    lb.classList.toggle("lightbox--single", list.length < 2);
    // pré-carrega vizinhas
    [idx - 1, idx + 1].forEach(function (i) {
      if (list[i]) { var p = new Image(); p.src = list[i].currentSrc || list[i].src; }
    });
  }
  function go(d) { if (list.length < 2) return; idx = (idx + d + list.length) % list.length; show(); }
  function openLb(img) {
    if (!lb) buildLightbox();
    list = $$("img[data-zoom]").filter(function (i) { return i.complete && i.naturalWidth > 0 && !i.closest(".is-missing"); });
    idx = Math.max(0, list.indexOf(img));
    lastFocus = doc.activeElement;
    show();
    lb.classList.add("is-open");
    root.classList.add("nav-open");
    $(".lightbox__close", lb).focus();
  }
  function closeLb() {
    if (!lb) return;
    lb.classList.remove("is-open");
    root.classList.remove("nav-open");
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  doc.addEventListener("click", function (e) {
    var fig = e.target.closest && e.target.closest("[data-zoomable]");
    if (!fig) return;
    var img = $("img[data-zoom]", fig);
    if (img) openLb(img);
  });
  doc.addEventListener("keydown", function (e) {
    if (lb && lb.classList.contains("is-open")) {
      if (e.key === "Escape") { e.stopPropagation(); closeLb(); }
      if (e.key === "ArrowLeft") go(-1);
      if (e.key === "ArrowRight") go(1);
      return;
    }
    if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches("[data-zoomable]")) {
      e.preventDefault();
      var img = $("img[data-zoom]", e.target);
      if (img) openLb(img);
    }
  }, true);
  $$("[data-zoomable]").forEach(function (f) { f.tabIndex = 0; f.setAttribute("role", "button"); f.setAttribute("aria-label", T.zoom); });

  // botões ainda sem endereço (href="#") não devem rolar a página para o topo
  doc.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href="#"]');
    if (a) e.preventDefault();
  });

  /* ======================================================================
     6) Copiar a chave Pix
     ====================================================================== */
  var toast;
  function say(msg) {
    if (!toast) { toast = doc.createElement("div"); toast.className = "toast"; toast.setAttribute("role", "status"); doc.body.appendChild(toast); }
    toast.textContent = msg;
    toast.classList.add("is-show");
    clearTimeout(say.t);
    say.t = setTimeout(function () { toast.classList.remove("is-show"); }, 2200);
  }
  doc.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-copy]");
    if (!b) return;
    var text = b.getAttribute("data-copy");
    var done = function () { say(T.copied); };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
    } else fallback(text, done);
  });
  function fallback(text, done) {
    var ta = doc.createElement("textarea");
    ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    doc.body.appendChild(ta); ta.select();
    try { doc.execCommand("copy"); done(); } catch (err) { say(T.copy_manual + text); }
    ta.remove();
  }
})();
