/* CineBook booking flow (demo checkout: nothing is charged, bookings stay in this browser). */
(function () {
  "use strict";
  var cat = JSON.parse(document.getElementById("catalog").textContent);
  var movies = cat.movies, cinemas = cat.cinemas;
  var PRICE = 250, PREMIUM = 350, FEE = 30, MAX = 8, KEY = "cinebook_bookings";
  var TIMES = ["10:30 AM", "1:45 PM", "4:30 PM", "7:15 PM", "10:00 PM"];
  var ROWS = "ABCDEF", COLS = 8, PREM_ROWS = "EF";
  var $ = function (id) { return document.getElementById(id); };
  var st = { movie: 0, cinema: 0, date: 0, time: 3, seats: [], promo: "" };
  var params = new URLSearchParams(location.search);

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (text != null) n.textContent = text; return n;
  }
  function opt(sel, items, selected) {
    sel.textContent = "";
    items.forEach(function (t, i) { var o = el("option", { value: i }, t); if (i === selected) o.selected = true; sel.appendChild(o); });
  }
  function hash(s) { var h = 7; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; }
  var dates = [];
  for (var d = 0; d < 6; d++) { var x = new Date(); x.setDate(x.getDate() + d); dates.push(x); }
  function dlabel(x) { return x.toLocaleDateString("en-IN", { weekday: "short", day: "numeric", month: "short" }); }
  function taken() {
    var key = st.movie + "|" + st.cinema + "|" + st.date + "|" + st.time, out = {};
    var mine = loadAll().filter(function (b) { return b.key === key; });
    mine.forEach(function (b) { b.seats.forEach(function (s) { out[s] = 1; }); });
    ROWS.split("").forEach(function (r) { for (var c = 1; c <= COLS; c++) { if (hash(key + r + c) % 100 < 22) out[r + c] = 1; } });
    return out;
  }
  function loadAll() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  function saveAll(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) { /* storage blocked */ } }
  function promoCheck(code, sub) {
    code = (code || "").trim().toUpperCase(); if (!code) return { off: 0, msg: "" };
    var dow = dates[st.date].getDay();
    if (code === "CINE100") return loadAll().length === 0 ? { off: Math.min(100, sub), msg: "CINE100 applied: ₹100 off." } : { off: 0, msg: "CINE100 is for your first booking only." };
    if (code === "GROUP15") return st.seats.length >= 6 ? { off: Math.round(sub * 0.15), msg: "GROUP15 applied: 15% off." } : { off: 0, msg: "GROUP15 needs 6 or more seats." };
    if (code === "WEEKDAY10") return dow >= 1 && dow <= 4 ? { off: Math.round(sub * 0.10), msg: "WEEKDAY10 applied: 10% off." } : { off: 0, msg: "WEEKDAY10 works for Monday to Thursday shows." };
    return { off: 0, msg: "That code is not valid. Check the spelling or see the offers page." };
  }
  function price(s) { return PREM_ROWS.indexOf(s[0]) > -1 ? PREMIUM : PRICE; }

  function setup() {
    var slug = params.get("movie"), cn = params.get("cinema");
    movies.forEach(function (m, i) { if (m.slug === slug) st.movie = i; });
    cinemas.forEach(function (c, i) { if (c.slug === cn) st.cinema = i; });
    opt($("sel-movie"), movies.map(function (m) { return m.title; }), st.movie);
    opt($("sel-cinema"), cinemas.map(function (c) { return c.name + " (" + c.city + ")"; }), st.cinema);
    opt($("sel-date"), dates.map(dlabel), 0);
    opt($("sel-time"), TIMES, st.time);
    ["movie", "cinema", "date", "time"].forEach(function (k) {
      $("sel-" + k).addEventListener("change", function (e) { st[k] = +e.target.value; st.seats = []; draw(); });
    });
    draw(); renderBookings();
  }
  function draw() {
    var t = taken(), g = $("seat-grid"); g.textContent = "";
    ROWS.split("").forEach(function (r) {
      for (var c = 1; c <= COLS; c++) {
        var n = r + c, b = el("button", { type: "button", "class": "seat" + (PREM_ROWS.indexOf(r) > -1 ? " prem" : "") + (t[n] ? " taken" : ""), "aria-label": "Seat " + n + (PREM_ROWS.indexOf(r) > -1 ? ", premium" : "") + (t[n] ? ", booked" : ""), "aria-pressed": st.seats.indexOf(n) > -1 ? "true" : "false" }, n);
        if (t[n]) b.disabled = true;
        b.addEventListener("click", function () { toggle(this.textContent); });
        g.appendChild(b);
      }
    });
    summary();
  }
  function toggle(n) {
    var i = st.seats.indexOf(n);
    if (i > -1) st.seats.splice(i, 1);
    else if (st.seats.length >= MAX) { $("seat-msg").textContent = "You can book up to " + MAX + " seats at a time."; return; }
    else st.seats.push(n);
    $("seat-msg").textContent = ""; st.seats.sort(); draw();
    var again = document.querySelector('.seat[aria-label^="Seat ' + n + '"]'); if (again) again.focus();
  }
  function summary() {
    var m = movies[st.movie], c = cinemas[st.cinema], sub = st.seats.reduce(function (a, s) { return a + price(s); }, 0);
    var fee = st.seats.length ? FEE : 0, pr = promoCheck(st.promo, sub), off = st.seats.length ? pr.off : 0;
    $("promo-msg").textContent = st.promo ? pr.msg : ""; $("promo-msg").style.color = off ? "var(--green)" : "var(--red)";
    $("disc-row").hidden = !off; $("s-disc").textContent = "-₹" + off;
    $("s-movie").textContent = m.title; $("s-cinema").textContent = c.name;
    $("s-when").textContent = dlabel(dates[st.date]) + ", " + TIMES[st.time];
    $("s-seats").textContent = st.seats.length ? st.seats.join(", ") : "None yet";
    $("s-sub").textContent = "₹" + sub; $("s-fee").textContent = "₹" + fee; $("s-total").textContent = "₹" + (sub - off + fee);
    $("confirm-btn").disabled = !st.seats.length;
  }
  $("booking-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var name = $("b-name"), mail = $("b-email"), err = $("b-err");
    var ok = name.value.trim().length > 1 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim());
    name.setAttribute("aria-invalid", String(name.value.trim().length < 2));
    mail.setAttribute("aria-invalid", String(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim())));
    if (!ok) { err.textContent = "Enter your name and a valid email address to confirm."; return; }
    if (!st.seats.length) { err.textContent = "Choose at least one seat first."; return; }
    err.textContent = "";
    var sub = st.seats.reduce(function (a, s) { return a + price(s); }, 0);
    var rec = { id: "CB" + String(Math.floor(100000 + Math.random() * 900000)), key: st.movie + "|" + st.cinema + "|" + st.date + "|" + st.time,
      movie: movies[st.movie].title, cinema: cinemas[st.cinema].name, when: dlabel(dates[st.date]) + ", " + TIMES[st.time],
      seats: st.seats.slice(), total: sub - promoCheck(st.promo, sub).off + FEE, name: name.value.trim() };
    var all = loadAll(); all.push(rec); saveAll(all);
    st.seats = []; st.promo = ""; $("b-promo").value = ""; draw(); renderBookings();
    var ok2 = $("done"); ok2.textContent = "Booking " + rec.id + " confirmed for " + rec.movie + ", " + rec.when + ", seats " + rec.seats.join(", ") + ". This is a demo booking, so no payment was taken.";
    ok2.className = "status ok show"; ok2.focus(); ok2.scrollIntoView({ behavior: "smooth", block: "center" });
    e.target.reset();
  });
  function renderBookings() {
    var box = $("my-bookings"), all = loadAll().slice().reverse(); box.textContent = "";
    if (!all.length) { box.appendChild(el("p", { "class": "muted" }, "No bookings yet. Pick seats above and confirm to see your tickets here.")); $("clear-btn").hidden = true; return; }
    $("clear-btn").hidden = false;
    all.forEach(function (b) {
      var t = el("div", { "class": "tick" }), s = el("div", { "class": "stubl" }, b.id), body = el("div", { "class": "tb" });
      body.appendChild(el("h3", {}, b.movie));
      body.appendChild(el("p", { "class": "muted" }, b.cinema + " · " + b.when));
      body.appendChild(el("p", {}, "Seats " + b.seats.join(", ") + " · ₹" + b.total));
      t.appendChild(s); t.appendChild(body); box.appendChild(t);
    });
  }
  $("promo-btn").addEventListener("click", function () { st.promo = $("b-promo").value.trim(); if (!st.promo) $("promo-msg").textContent = "Type a promo code first."; else summary(); });
  $("clear-btn").addEventListener("click", function () { saveAll([]); draw(); renderBookings(); });
  setup();
})();
