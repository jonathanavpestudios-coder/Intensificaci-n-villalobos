/* he puesto una Animaciones que se repiten al entrar y salir de pantalla.
   Al bajar: aparecen desde abajo y se retiran hacia arriba.
   Al subir: aparecen desde arriba y se retiran hacia abajo. */
document.addEventListener("DOMContentLoaded", () => {
  const items = document.querySelectorAll(".reveal");
  let previousY = window.scrollY;
  let scrollDirection = "down";

  window.addEventListener("scroll", () => {
    const currentY = window.scrollY;
    if (currentY < previousY) scrollDirection = "up";
    else if (currentY > previousY) scrollDirection = "down";
    previousY = currentY;
  }, { passive: true });

  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        const element = entry.target;
        element.dataset.motion = scrollDirection;
        if (entry.isIntersecting) {
          element.classList.add("visible");
        } else {
          element.classList.remove("visible");
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -4% 0px" });
    items.forEach(item => observer.observe(item));
  } else {
    items.forEach(item => item.classList.add("visible"));
  }

  const toggle = document.getElementById("menu-toggle");
  const nav = document.getElementById("main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const opened = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(opened));
      toggle.textContent = opened ? "✕" : "☰";
    });
    nav.querySelectorAll("a").forEach(link => link.addEventListener("click", () => {
      nav.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.textContent = "☰";
    }));
  }
});
