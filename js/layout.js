/* ==========================================================================
   Jaguaracambé — menu, faixa do topo e rodapé (um só lugar para todas as páginas)
   Para mudar um link do menu, um texto do rodapé ou uma rede social, edite aqui.
   ========================================================================== */

/* Idioma da página: vem de <html lang="..."> (pt, en ou es). As páginas das pastas en/ e es/ usam data-root="../". */
var JACB_LANG = (document.documentElement.lang || "pt").slice(0, 2);
if (["pt", "en", "es", "it"].indexOf(JACB_LANG) < 0) JACB_LANG = "pt";
var JACB_ROOT = document.documentElement.getAttribute("data-root") || "";

/* Textos do menu, do rodapé e dos avisos nos três idiomas. Para mudar uma frase, edite aqui. */
window.JACB_I18N = {
  pt: {
    home: "Jaguaracambé — página inicial", about: "Sobre a ONG", projects: "Projetos", species: "Espécies", support: "Apoie",
    edu: "Educação Ambiental", pequi: "Sou eu, Pequi", health: "Avaliação Sanitária", monitoring: "Monitoramento",
    canids: "Canídeos", felids: "Felídeos", mephitids: "Mefitídeos", mustelids: "Mustelídeos", procyonids: "Procionídeos",
    main_nav: "Principal", footer_nav: "Rodapé", menu_open: "Abrir menu", menu_close: "Fechar menu", lang_label: "Idioma",
    f_title: "Apoie", f_title_b: "a Jaguaracambé",
    f_lead: "Ajude a desenvolver pesquisas e projetos que tenham como objetivo promover a conservação da biodiversidade.",
    qr_alt: "QR Code para doação via Pix", pix_label: "Chave Pix", pix_copy: "Copiar chave",
    f_ong: "A ONG", f_who: "Quem somos", f_team: "Equipe JACB", f_partners: "Parceiros", f_social: "Acesse nossas redes",
    copyright: "© Copyright Jaguaracambé - Associação para Conservação da Biodiversidade",
    lb_label: "Foto ampliada", lb_close: "Fechar", lb_prev: "Foto anterior", lb_next: "Próxima foto", zoom: "Ampliar foto",
    copied: "Chave Pix copiada!", copy_manual: "Copie manualmente: ", missing_img: "Falta a imagem:", missing_video: "Falta o vídeo:"
  },
  en: {
    home: "Jaguaracambé — home page", about: "About us", projects: "Projects", species: "Species", support: "Support us",
    edu: "Environmental Education", pequi: "It's me, Pequi", health: "Health Assessment", monitoring: "Monitoring",
    canids: "Canids", felids: "Felids", mephitids: "Mephitids", mustelids: "Mustelids", procyonids: "Procyonids",
    main_nav: "Main", footer_nav: "Footer", menu_open: "Open menu", menu_close: "Close menu", lang_label: "Language",
    f_title: "Support", f_title_b: "Jaguaracambé",
    f_lead: "Help us develop research and projects that aim to promote biodiversity conservation.",
    qr_alt: "QR Code for donations via Pix", pix_label: "Pix key", pix_copy: "Copy key",
    f_ong: "The NGO", f_who: "About us", f_team: "JACB Team", f_partners: "Partners", f_social: "Follow us",
    copyright: "© Copyright Jaguaracambé - Association for Biodiversity Conservation",
    lb_label: "Enlarged photo", lb_close: "Close", lb_prev: "Previous photo", lb_next: "Next photo", zoom: "Enlarge photo",
    copied: "Pix key copied!", copy_manual: "Copy manually: ", missing_img: "Image missing:", missing_video: "Video missing:"
  },
  es: {
    home: "Jaguaracambé — página de inicio", about: "Quiénes somos", projects: "Proyectos", species: "Especies", support: "Apoya",
    edu: "Educación Ambiental", pequi: "Soy yo, Pequi", health: "Evaluación Sanitaria", monitoring: "Monitoreo",
    canids: "Cánidos", felids: "Félidos", mephitids: "Mefítidos", mustelids: "Mustélidos", procyonids: "Prociónidos",
    main_nav: "Principal", footer_nav: "Pie de página", menu_open: "Abrir menú", menu_close: "Cerrar menú", lang_label: "Idioma",
    f_title: "Apoya a", f_title_b: "Jaguaracambé",
    f_lead: "Ayúdanos a desarrollar investigaciones y proyectos que tengan como objetivo promover la conservación de la biodiversidad.",
    qr_alt: "Código QR para donar con Pix", pix_label: "Clave Pix", pix_copy: "Copiar clave",
    f_ong: "La ONG", f_who: "Quiénes somos", f_team: "Equipo JACB", f_partners: "Aliados", f_social: "Síguenos en las redes",
    copyright: "© Copyright Jaguaracambé - Asociación para la Conservación de la Biodiversidad",
    lb_label: "Foto ampliada", lb_close: "Cerrar", lb_prev: "Foto anterior", lb_next: "Foto siguiente", zoom: "Ampliar foto",
    copied: "¡Clave Pix copiada!", copy_manual: "Copia manualmente: ", missing_img: "Falta la imagen:", missing_video: "Falta el video:"
  },
  it: {
    home: "Jaguaracambé — pagina iniziale", about: "Chi siamo", projects: "Progetti", species: "Specie", support: "Sostienici",
    edu: "Educazione Ambientale", pequi: "Sono io, Pequi", health: "Valutazione Sanitaria", monitoring: "Monitoraggio",
    canids: "Canidi", felids: "Felidi", mephitids: "Mefitidi", mustelids: "Mustelidi", procyonids: "Procionidi",
    main_nav: "Principale", footer_nav: "Piè di pagina", menu_open: "Apri il menu", menu_close: "Chiudi il menu", lang_label: "Lingua",
    f_title: "Sostieni", f_title_b: "Jaguaracambé",
    f_lead: "Aiutaci a sviluppare ricerche e progetti che mirano a promuovere la conservazione della biodiversità.",
    qr_alt: "Codice QR per donare con Pix", pix_label: "Chiave Pix", pix_copy: "Copia la chiave",
    f_ong: "L'ONG", f_who: "Chi siamo", f_team: "Team JACB", f_partners: "Partner", f_social: "Seguici sui social",
    copyright: "© Copyright Jaguaracambé - Associazione per la Conservazione della Biodiversità",
    lb_label: "Foto ingrandita", lb_close: "Chiudi", lb_prev: "Foto precedente", lb_next: "Foto successiva", zoom: "Ingrandisci la foto",
    copied: "Chiave Pix copiata!", copy_manual: "Copia manualmente: ", missing_img: "Immagine mancante:", missing_video: "Video mancante:"
  }
};
window.JACB_T = window.JACB_I18N[JACB_LANG];

window.JACB_SITE = {
  pix: "financeiro@jaguaracambe.org.br",
  copyright: window.JACB_T.copyright,

  // "page" = data-page de cada página, usado para destacar o item atual do menu
  nav: [
    { label: window.JACB_T.about, href: "index.html#quem-somos" },
    {
      label: window.JACB_T.projects, id: "projetos", children: [
        { label: window.JACB_T.edu, href: "educacao-ambiental.html", page: "educacao" },
        { label: window.JACB_T.pequi, href: "sou-eu-pequi.html", page: "pequi" },
        { label: window.JACB_T.health, href: "avaliacao-sanitaria.html", page: "avaliacao" },
        { label: window.JACB_T.monitoring, href: "monitoramento.html", page: "monitoramento" }
      ]
    },
    {
      label: window.JACB_T.species, id: "especies", children: [
        { label: window.JACB_T.canids, href: "canideos.html", page: "canideos" },
        { label: window.JACB_T.felids, href: "felideos.html", page: "felideos" },
        { label: window.JACB_T.mephitids, href: "mefitideos.html", page: "mefitideos" },
        { label: window.JACB_T.mustelids, href: "mustelideos.html", page: "mustelideos" },
        { label: window.JACB_T.procyonids, href: "procionideos.html", page: "procionideos" }
      ]
    },
    { label: window.JACB_T.support, href: "#apoie", cta: true }
  ],

  social: [
    { cls: "s-ig", label: "Instagram", href: "https://www.instagram.com/ongjaguaracambe/" },
    { cls: "s-tt", label: "TikTok", href: "https://www.tiktok.com/@ongjaguaracambe" },
    { cls: "s-fb", label: "Facebook", href: "https://www.facebook.com/profile.php?id=100090318610135" },
    { cls: "s-in", label: "LinkedIn", href: "https://www.linkedin.com/company/jaguaracambe/" }
  ]
};

(function () {
  var S = window.JACB_SITE;
  var T = window.JACB_T, LANG = JACB_LANG, ROOT = JACB_ROOT;
  var page = document.body.getAttribute("data-page") || "";
  var IMG_ERR = 'onerror="__imgErr(this)" onload="__imgOk(this)"';

  var chev = '<svg class="nav__chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  var icons = {
    "s-ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "s-tt": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14.2 3h-3v11.6a2.5 2.5 0 1 1-2.5-2.5c.25 0 .5.04.73.1V9.1a5.6 5.6 0 1 0 4.77 5.54V9.3a6.7 6.7 0 0 0 3.8 1.2V7.4a3.8 3.8 0 0 1-3.8-3.4z"/></svg>',
    "s-fb": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.6 21v-7.6h2.6l.4-3h-3V8.5c0-.9.25-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.7V21z"/></svg>',
    "s-in": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="6.6" cy="6.6" r="2"/><rect x="4.8" y="9.6" width="3.6" height="9.6" rx=".4"/><path d="M10.6 9.6h3.4v1.4c.5-.9 1.7-1.7 3.4-1.7 3.2 0 3.8 2.1 3.8 4.8v5.1h-3.6v-4.5c0-1.1 0-2.5-1.6-2.5s-1.8 1.2-1.8 2.4v4.6h-3.6z"/></svg>'
  };

  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;"); }

  /* ---------- menu ---------- */
  var items = S.nav.map(function (it) {
    if (it.children) {
      var current = it.children.some(function (c) { return c.page === page; });
      var subs = it.children.map(function (c) {
        return '<li><a href="' + c.href + '"' + (c.page === page ? ' class="is-current" aria-current="page"' : "") + ">" + c.label + "</a></li>";
      }).join("");
      return '<li class="has-sub"><button type="button" class="nav__link' + (current ? " is-current" : "") +
        '" aria-expanded="false" aria-haspopup="true" aria-controls="sub-' + it.id + '">' + it.label + chev +
        '</button><ul class="subnav" id="sub-' + it.id + '">' + subs + "</ul></li>";
    }
    return '<li><a class="nav__link' + (it.cta ? " nav__cta" : "") + '" href="' + it.href + '">' + it.label + "</a></li>";
  }).join("");

  /* ---------- seletor de idioma (PT | EN | ES) ---------- */
  var file = location.pathname.split("/").pop() || "index.html";
  function langHref(l) {
    var up = LANG === "pt" ? "" : "../";
    return (l === "pt" ? up : up + l + "/") + file;
  }
  var langNames = { pt: "PT", en: "EN", es: "ES", it: "IT" }, langFull = { pt: "Português", en: "English", es: "Español", it: "Italiano" };
  var FLAGS = {
    pt: '<rect width="24" height="16" fill="#229e45"/><path d="M12 2.2 21.6 8 12 13.8 2.4 8z" fill="#f8d90f"/><circle cx="12" cy="8" r="3.3" fill="#2b3a8c"/><path d="M8.9 7.2q3.3-.9 6.4 1.2" stroke="#fff" stroke-width=".7" fill="none"/>',
    en: '<rect width="24" height="16" fill="#1c3a8f"/><path d="M0 0l24 16M24 0 0 16" stroke="#fff" stroke-width="3"/><path d="M0 0l24 16M24 0 0 16" stroke="#c8102e" stroke-width="1"/><path d="M12 0v16M0 8h24" stroke="#fff" stroke-width="5"/><path d="M12 0v16M0 8h24" stroke="#c8102e" stroke-width="3"/>',
    es: '<rect width="24" height="16" fill="#c60b1e"/><rect y="4" width="24" height="8" fill="#ffc400"/>',
    it: '<rect width="24" height="16" fill="#fff"/><rect width="8" height="16" fill="#009246"/><rect x="16" width="8" height="16" fill="#ce2b37"/>'
  };
  function flag(l) { return '<svg class="flag" viewBox="0 0 24 16" width="20" height="14" aria-hidden="true" focusable="false"><clipPath id="fc-' + l + '"><rect width="24" height="16" rx="2.5"/></clipPath><g clip-path="url(#fc-' + l + ')">' + FLAGS[l] + "</g></svg>"; }
  var langs = '<li class="nav__lang" role="group" aria-label="' + T.lang_label + '">' + ["pt", "en", "es", "it"].map(function (l) {
    return '<a href="' + langHref(l) + '" hreflang="' + l + '" lang="' + l + '" title="' + langFull[l] + '" data-lang="' + l + '"' +
      (l === LANG ? ' class="is-current" aria-current="true"' : "") + ">" + flag(l) + "<span>" + langNames[l] + "</span></a>";
  }).join("") + "</li>";
  try {
    var saved = localStorage.getItem("jacb-lang");
    if (saved && saved !== LANG && /^(pt|en|es|it)$/.test(saved)) {
      location.replace(langHref(saved) + location.hash);
    } else if (!saved && LANG === "pt" && file === "index.html" && /^(en|es|it)/i.test(navigator.language || "")) {
      location.replace(langHref(navigator.language.slice(0, 2).toLowerCase()) + location.hash);
    }
  } catch (e) {}
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-lang]");
    if (a) { try { localStorage.setItem("jacb-lang", a.getAttribute("data-lang")); } catch (x) {} }
  });

  var header =
    '<header class="site-header" id="site-header"><div class="container site-header__bar">' +
    '<a class="logo" href="index.html" aria-label="' + T.home + '">' +
    '<span class="logo__w"><img src="' + ROOT + 'assets/img/marca/logo-horizontal-branco.svg" alt="Jaguaracambé" data-text-fallback ' + IMG_ERR + "></span>" +
    '<span class="logo__c"><img src="' + ROOT + 'assets/img/marca/logo-horizontal-cor.svg" alt="Jaguaracambé" data-text-fallback ' + IMG_ERR + "></span></a>" +
    '<button type="button" class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="' + T.menu_open + '">' +
    '<span class="nav-toggle__bars" aria-hidden="true"><span></span><span></span><span></span></span></button>' +
    '<nav class="nav" id="site-nav" aria-label="' + T.main_nav + '"><ul class="nav__list">' + items + langs + "</ul></nav>" +
    "</div></header>";

  /* ---------- rodapé ---------- */
  var social = S.social.map(function (s) {
    return '<li><a class="' + s.cls + '" href="' + s.href + '" target="_blank" rel="noopener" aria-label="' + s.label + '">' + icons[s.cls] + "</a></li>";
  }).join("");

  // links do rodapé (usa o mesmo menu do topo)
  var cols = S.nav.filter(function (n) { return n.children; }).map(function (n) {
    return '<div class="footer__col"><h3>' + n.label + '</h3><ul>' + n.children.map(function (c) {
      return '<li><a href="' + c.href + '">' + c.label + "</a></li>";
    }).join("") + "</ul></div>";
  }).join("");

  var footer =
    '<footer class="site-footer" id="apoie">' +
    '<img class="bg" src="' + ROOT + 'assets/img/fundos/rodape.jpg" alt="" data-optional ' + IMG_ERR + ">" +
    '<div class="container site-footer__inner">' +
    '<div class="footer__donate">' +
    '<h2 class="footer__title">' + T.f_title + ' <span>' + T.f_title_b + '</span></h2>' +
    '<p class="footer__lead">' + T.f_lead + '</p>' +
    '<div class="donate">' +
    '<figure class="media qr" data-zoomable><img src="' + ROOT + 'assets/img/marca/qrcode-pix.png" alt="' + T.qr_alt + '" data-zoom ' + IMG_ERR + "></figure>" +
    '<div class="donate__info"><span class="pix__label">' + T.pix_label + '</span>' +
    '<span class="pix__key">' + S.pix + "</span>" +
    '<button type="button" class="pix__copy" data-copy="' + esc(S.pix) + '">' + T.pix_copy + '</button></div>' +
    "</div></div>" +
    '<nav class="footer__nav" aria-label="' + T.footer_nav + '"><div class="footer__col"><h3>' + T.f_ong + '</h3><ul>' +
    '<li><a href="index.html#quem-somos">' + T.f_who + '</a></li><li><a href="index.html#equipe">' + T.f_team + '</a></li><li><a href="index.html#parceiros">' + T.f_partners + '</a></li></ul></div>' + cols + "</nav>" +
    '<div class="footer__brand">' +
    '<img class="footer__logo" src="' + ROOT + 'assets/img/marca/logo-horizontal-branco.svg" alt="Jaguaracambé" data-text-fallback ' + IMG_ERR + ">" +
    '<h2 class="footer__social-title">' + T.f_social + '</h2>' +
    '<ul class="social">' + social + "</ul>" +
    "</div></div>" +
    '<div class="copyright">' + S.copyright + "</div></footer>";

  var top = document.getElementById("site-top");
  var bottom = document.getElementById("site-footer");
  if (top) top.outerHTML = header;
  if (bottom) bottom.outerHTML = footer;
})();
