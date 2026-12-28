/* Focus Soundscapes: reveal on scroll, and the forms. */
(function () {
  "use strict";

  /* Paste the address of a form service here (e.g. Formspree) to switch the forms on.
     While it is empty, forms tell the visitor that nothing was sent. */
  var FORM_ENDPOINT = "";

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  document.querySelectorAll("form").forEach(function (form) {
    var status = form.querySelector(".status");
    var button = form.querySelector("button");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector(".trap input").value) return;
      if (!FORM_ENDPOINT) {
        status.textContent = "Design preview: this form isn't connected yet, so nothing was sent.";
        return;
      }
      button.disabled = true;
      status.textContent = "Sending…";
      fetch(FORM_ENDPOINT, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          form.reset();
          status.textContent = "Thank you, your message has been sent.";
        })
        .catch(function () { status.textContent = "Sorry, that didn't send. Please try again."; })
        .finally(function () { button.disabled = false; });
    });
  });
})();
