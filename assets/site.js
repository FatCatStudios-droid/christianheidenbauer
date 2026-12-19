/* Shared on all pages: header comes back when scrolling up, plus a "back to top" button. */
(function () {
  var head = document.querySelector(".site-head"); if (!head) return;
  var top = document.createElement("button");
  top.className = "to-top"; top.type = "button"; top.setAttribute("aria-label", "Back to top");
  top.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5l-7 7m7-7l7 7M12 5v15"/></svg>';
  var veil = document.createElement("div"); veil.className = "veil"; document.body.appendChild(veil);
  top.addEventListener("click", function () {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || window.scrollY < window.innerHeight * 1.5) { window.scrollTo({ top: 0, behavior: "smooth" }); return; }
    veil.classList.add("on");
    setTimeout(function () {
      window.scrollTo({ top: 0, behavior: "instant" });
      requestAnimationFrame(function () { veil.classList.remove("on"); });
    }, 260);
  });
  document.body.appendChild(top);
  var lastY = window.scrollY, ticking = false;
  function update() {
    var y = window.scrollY, vh = window.innerHeight, open = document.body.classList.contains("menu-open");
    var past = y > vh * 0.6;
    head.classList.toggle("stuck", past || (open && head.classList.contains("stuck")));
    if (past && !open) head.classList.toggle("hide", y > lastY + 2 ? true : y < lastY - 2 ? false : head.classList.contains("hide"));
    if (!past || open) head.classList.remove("hide");
    top.classList.toggle("show", y > vh * 1.2);
    lastY = y; ticking = false;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  update();
})();
