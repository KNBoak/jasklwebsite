// jaskl.ca: theme toggle, screenshot lightbox, copy-email. Shared by every page.
(function () {
  var root = document.documentElement;

  // Theme: follows the device until the button picks one (saved as jaskl.theme, read in <head> to avoid a flash).
  var themeBtn = document.getElementById("theme");
  if (themeBtn) {
    var isDark = function () { return root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; };
    var label = function () { var d = isDark(); themeBtn.setAttribute("aria-label", d ? "Switch to light mode" : "Switch to dark mode"); themeBtn.title = d ? "Light mode" : "Dark mode"; };
    themeBtn.addEventListener("click", function () {
      var t = isDark() ? "light" : "dark";
      root.dataset.theme = t;
      try { localStorage.setItem("jaskl.theme", t); } catch (e) {}
      label();
    });
    label();
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  // Screenshot lightbox: every .shot button opens its image full size; arrows and swipes step through.
  var shots = [].slice.call(document.querySelectorAll(".shot"));
  var box = document.getElementById("lightbox");
  if (shots.length && box && box.showModal) {
    var img = box.querySelector("img"), count = box.querySelector(".lb-count"), cap = box.querySelector(".lb-cap"), at = 0;
    var show = function (i) {
      at = (i + shots.length) % shots.length;
      var s = shots[at], thumb = s.querySelector("img");
      img.src = s.dataset.full || thumb.src; img.alt = thumb.alt;
      count.textContent = (at + 1) + " of " + shots.length;
      cap.textContent = thumb.alt;
    };
    shots.forEach(function (s, i) { s.addEventListener("click", function () { show(i); box.showModal(); }); });
    box.querySelector(".lb-prev").addEventListener("click", function () { show(at - 1); });
    box.querySelector(".lb-next").addEventListener("click", function () { show(at + 1); });
    box.querySelector(".lb-close").addEventListener("click", function () { box.close(); });
    box.addEventListener("click", function (e) { if (e.target === box || e.target.classList.contains("lightbox-inner")) box.close(); });
    box.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); show(at - 1); }
      if (e.key === "ArrowRight") { e.preventDefault(); show(at + 1); }
    });
    var x0 = null;
    box.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    box.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 40) show(at + (dx < 0 ? 1 : -1));
    });
  }

  // Demo video: play when it scrolls into view, pause when it leaves (muted, so browsers allow it).
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  [].forEach.call(document.querySelectorAll("video[data-autoplay]"), function (v) {
    if (reduce || !("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); });
    }, { threshold: 0.5 }).observe(v);
  });

  // Copy the contact address.
  var copy = document.getElementById("copy"), copied = document.getElementById("copied");
  if (copy && copied) {
    var EMAIL = copy.dataset.email;
    copy.addEventListener("click", function () {
      var done = function (ok) { copied.textContent = ok ? "Copied " + EMAIL : "Copy failed. The address is " + EMAIL; setTimeout(function () { copied.textContent = ""; }, 4000); };
      if (navigator.clipboard) navigator.clipboard.writeText(EMAIL).then(function () { done(true); }, function () { done(false); });
      else done(false);
    });
  }
})();
