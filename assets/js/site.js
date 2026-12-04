/* CineBook site script: navigation, movie filter, validated forms. No dependencies. */
(function () {
  "use strict";

  /* mobile navigation */
  var btn = document.getElementById("menu-btn"), nav = document.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.focus();
      }
    });
  }

  /* movie filter (progressive enhancement: all cards are in the HTML already) */
  var chips = document.querySelectorAll("[data-filter]"), cards = document.querySelectorAll("[data-genre]");
  var search = document.getElementById("movie-search"), live = document.getElementById("filter-count");
  function applyFilter() {
    var g = (document.querySelector("[data-filter][aria-pressed=true]") || {}).dataset;
    var genre = g ? g.filter : "all", q = search ? search.value.trim().toLowerCase() : "", shown = 0;
    cards.forEach(function (c) {
      var ok = (genre === "all" || c.dataset.genre.indexOf(genre) > -1) && (!q || c.dataset.title.indexOf(q) > -1);
      c.hidden = !ok; if (ok) shown++;
    });
    if (live) live.textContent = shown ? shown + (shown === 1 ? " movie shown" : " movies shown") : "No movies match. Try another title or genre.";
  }
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      chips.forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
      c.setAttribute("aria-pressed", "true"); applyFilter();
    });
  });
  if (search) search.addEventListener("input", applyFilter);

  /* forms */
  var rules = {
    name: function (v) { return v.trim().length >= 2 || "Enter your name (at least 2 characters)."; },
    email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || "Enter a valid email address, like name@example.com."; },
    phone: function (v) { return !v.trim() || /^[+]?[0-9\s\-]{8,16}$/.test(v.trim()) || "Enter a valid phone number or leave it empty."; },
    subject: function (v) { return v !== "" || "Choose what your message is about."; },
    message: function (v) { return v.trim().length >= 10 || "Write at least 10 characters so we can help."; },
    consent: function (v, el) { return el.checked || "Please tick the box to agree to our Privacy Policy."; }
  };
  function check(el) {
    var rule = rules[el.name]; if (!rule) return true;
    var res = rule(el.value, el), err = document.getElementById(el.id + "-err");
    var bad = res !== true;
    el.setAttribute("aria-invalid", bad ? "true" : "false");
    if (err) err.textContent = bad ? res : "";
    return !bad;
  }
  document.querySelectorAll("form[data-form]").forEach(function (form) {
    var status = form.querySelector(".status");
    function say(msg, ok) {
      if (!status) return; status.textContent = msg; status.className = "status show " + (ok ? "ok" : "bad");
    }
    form.querySelectorAll("input,textarea,select").forEach(function (el) {
      el.addEventListener("blur", function () { if (el.name) check(el); });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.elements.company && form.elements.company.value) return; /* honeypot */
      var first = null, ok = true;
      Array.prototype.forEach.call(form.elements, function (el) {
        if (el.name && !check(el)) { ok = false; if (!first) first = el; }
      });
      if (!ok) { say("Please fix the highlighted fields and try again.", false); first.focus(); return; }
      var data = new FormData(form), endpoint = form.dataset.endpoint, kind = form.dataset.form;
      if (endpoint) {
        say("Sending…", true);
        fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } })
          .then(function (r) { if (!r.ok) throw new Error(); form.reset(); say(kind === "newsletter" ? "You are subscribed. Watch your inbox." : "Thanks! Your message is sent. We reply within one working day.", true); })
          .catch(function () { say("Could not send right now. Please email us directly.", false); });
      } else {
        var lines = []; data.forEach(function (v, k) { if (k !== "company" && k !== "consent") lines.push(k + ": " + v); });
        var subj = kind === "newsletter" ? "Newsletter subscription" : "Website enquiry";
        window.location.href = "mailto:" + form.dataset.mailto + "?subject=" + encodeURIComponent(subj) + "&body=" + encodeURIComponent(lines.join("\n"));
        say("Your email app should open with the message ready to send.", true);
      }
    });
  });
})();
