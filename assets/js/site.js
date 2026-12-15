/* MOAD Agency · site behaviour
   1. Mobile menu   2. Header hides on scroll down   3. Calendly booking (loaded only on click)
   4. Enquiry form: service preselect from ?service=, send through FormSubmit, email fallback */
(function () {
  "use strict";

  var CALENDLY_URL = "https://calendly.com/madjoudani/30min";
  var FORM_ENDPOINT = "https://api.web3forms.com/submit";
  var FALLBACK_EMAIL = "info@themoadagency.com";

  /* 1. Mobile menu */
  var body = document.body;
  var menu = document.getElementById("menu");
  var openBtn = document.querySelector(".menu-toggle");
  var closeBtn = document.querySelector(".menu-close");
  function setMenu(open) {
    if (!menu) return;
    menu.classList.toggle("is-open", open);
    body.classList.toggle("menu-open", open);
    if (openBtn) openBtn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open && closeBtn) closeBtn.focus();
    if (!open && openBtn) openBtn.focus();
  }
  function closeQuiet() {
    if (!menu || !menu.classList.contains("is-open")) return;
    menu.classList.remove("is-open");
    body.classList.remove("menu-open");
    if (openBtn) openBtn.setAttribute("aria-expanded", "false");
  }
  if (openBtn) openBtn.addEventListener("click", function () { setMenu(true); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setMenu(false); });
  if (menu) {
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeQuiet();
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menu && menu.classList.contains("is-open")) setMenu(false);
  });

  /* 2. Header hides when scrolling down, returns when scrolling up */
  var header = document.querySelector(".site-header");
  var lastY = window.scrollY;
  window.addEventListener("scroll", function () {
    if (!header || body.classList.contains("menu-open")) return;
    var y = window.scrollY;
    if (y > lastY && y > 160) header.classList.add("is-hidden");
    else header.classList.remove("is-hidden");
    lastY = y;
  }, { passive: true });
  document.addEventListener("focusin", function () { if (header) header.classList.remove("is-hidden"); });

  /* 3. Calendly: nothing from Calendly loads until a visitor chooses to book */
  var calendlyLoading = null;
  function loadCalendly() {
    if (window.Calendly) return Promise.resolve();
    if (calendlyLoading) return calendlyLoading;
    calendlyLoading = new Promise(function (resolve, reject) {
      var css = document.createElement("link");
      css.rel = "stylesheet";
      css.href = "https://assets.calendly.com/assets/external/widget.css";
      document.head.appendChild(css);
      var s = document.createElement("script");
      s.src = "https://assets.calendly.com/assets/external/widget.js";
      s.async = true;
      s.onload = function () { resolve(); };
      s.onerror = function () { reject(); };
      document.head.appendChild(s);
    });
    return calendlyLoading;
  }
  document.querySelectorAll(".js-book").forEach(function (el) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      closeQuiet();
      var url = CALENDLY_URL + "?background_color=ffffff&text_color=141414&primary_color=2e211b";
      loadCalendly().then(function () {
        if (window.Calendly) window.Calendly.initPopupWidget({ url: url });
        else window.open(CALENDLY_URL, "_blank", "noopener");
      }).catch(function () { window.open(CALENDLY_URL, "_blank", "noopener"); });
    });
  });

  /* 4. Enquiry form */
  var form = document.getElementById("enquiry-form");
  if (!form) return;
  var select = document.getElementById("f-interest");
  var params = new URLSearchParams(window.location.search);
  var wanted = params.get("service");
  if (wanted && select) {
    for (var i = 0; i < select.options.length; i++) {
      if (select.options[i].value === wanted) { select.selectedIndex = i; break; }
    }
    if (window.location.hash === "#enquire") {
      setTimeout(function () { var n = document.getElementById("f-name"); if (n) n.focus({ preventScroll: true }); }, 300);
    }
  }

  function check(field) {
    var wrap = field.closest(".field");
    var ok = field.checkValidity();
    if (wrap) wrap.classList.toggle("invalid", !ok);
    field.setAttribute("aria-invalid", ok ? "false" : "true");
    return ok;
  }
  form.querySelectorAll("input[required], textarea[required]").forEach(function (f) {
    f.addEventListener("blur", function () { if (f.value) check(f); });
    f.addEventListener("input", function () { if (f.closest(".field").classList.contains("invalid")) check(f); });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var fields = form.querySelectorAll("input[required], textarea[required]");
    var firstBad = null;
    fields.forEach(function (f) { if (!check(f) && !firstBad) firstBad = f; });
    if (firstBad) { firstBad.focus(); return; }
    if (form.querySelector('[name="website_url"]').value) return;

    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent;
    btn.disabled = true;
    btn.textContent = "Sending";
    var el = form.elements;
    var data = {
      access_key: el.namedItem("access_key").value,
      subject: "Website enquiry: " + el.namedItem("name").value + " (" + el.namedItem("interest").value + ")",
      from_name: "MOAD website",
      name: el.namedItem("name").value,
      email: el.namedItem("email").value,
      interest: el.namedItem("interest").value,
      message: el.namedItem("message").value
    };
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 20000) : null;
    fetch(FORM_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(data),
      signal: ctrl ? ctrl.signal : undefined
    }).then(function (res) {
      return res.json().catch(function () { return {}; }).then(function (body) {
        if (!res.ok || !body.success) throw new Error("send failed");
      });
    }).then(function () {
      if (timer) clearTimeout(timer);
      form.querySelectorAll(".field, .form-actions").forEach(function (n) { n.hidden = true; });
      var ok = document.getElementById("form-ok");
      ok.classList.add("is-shown");
      ok.focus();
    }).catch(function () {
      if (timer) clearTimeout(timer);
      btn.disabled = false;
      btn.textContent = label;
      var subject = encodeURIComponent("Enquiry from the MOAD website: " + data.interest);
      var bodyText = encodeURIComponent(data.message + "\n\n" + data.name + "\n" + data.email);
      window.location.href = "mailto:" + FALLBACK_EMAIL + "?subject=" + subject + "&body=" + bodyText;
    });
  });
})();
