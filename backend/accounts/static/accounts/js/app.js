const password = document.querySelector("#mot-de-passe");
const eye = document.querySelector("#visibilite");

if (password && eye) {
  eye.hidden = false;
  eye.addEventListener("click", () => {
    const show = password.type === "password";
    password.type = show ? "text" : "password";
    eye.setAttribute("aria-label", show ? "Masquer le mot de passe" : "Afficher le mot de passe");
    eye.classList.toggle("visible", show);
  });
}

document.querySelectorAll(".account .eye-button").forEach(button => {
  const input = document.getElementById(button.getAttribute("aria-controls"));
  const label = button.dataset.label;
  button.hidden = false;
  button.addEventListener("click", () => {
    const show = input.type === "password";
    input.type = show ? "text" : "password";
    button.setAttribute("aria-label", (show ? "Masquer" : "Afficher") + " le champ « " + label + " »");
    button.classList.toggle("visible", show);
  });
});

const toggle = document.querySelector("#toggle");
const menu = document.querySelector("#menu");

if (toggle && menu) {
  const mobile = window.matchMedia("(max-width: 760px)");

  function displayMenu(open) {
    menu.hidden = !open;
    toggle.setAttribute("aria-expanded", String(open));
  }

  function adaptMenu() {
    toggle.hidden = !mobile.matches;
    displayMenu(!mobile.matches);
  }

  adaptMenu();
  mobile.addEventListener("change", adaptMenu);
  toggle.addEventListener("click", () => displayMenu(menu.hidden));
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && mobile.matches && !menu.hidden) {
      displayMenu(false);
      toggle.focus();
    }
  });
}
