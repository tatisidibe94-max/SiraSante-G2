import { roles, connecter, lireSession, deconnecter } from "./auth-simulation.js";

const pages = new Map([
  ["accueil", { titre: "Accueil", description: "Sélectionnez une rubrique dans le menu." }],
  ["reception", {
    titre: "Réception", roles: ["ACCUEIL"],
    description: "Espace de démonstration de l’agent d’accueil. Aucune visite n’est enregistrée.",
  }],
  ["caisse", {
    titre: "Caisse", roles: ["CAISSIER"],
    description: "Espace de démonstration du caissier. Aucun paiement n’est effectué.",
  }],
  ["dossiers-patients", {
    titre: "Dossiers patients",
    roles: ["MEDECIN_CHEF"],
    description: "Page de démonstration du contrôle d’accès. Aucun dossier patient n’est affiché.",
  }],
]);

const connexion = document.querySelector("#connexion");
const espace = document.querySelector("#espace");
const menu = document.querySelector("#menu");
const formulaireConnexion = document.querySelector("#login");
const titre = document.querySelector("#titre-espace");
const erreurConnexion = document.querySelector("#erreur-connexion");
const motDePasse = document.querySelector("#mot-de-passe");
const visibilite = document.querySelector("#visibilite");

function autorise(page, utilisateur) {
  return !page.roles || page.roles.includes(utilisateur.role);
}

function masquerMotDePasse() {
  motDePasse.type = "password";
  visibilite.setAttribute("aria-pressed", "false");
}

function afficherPage() {
  const utilisateur = lireSession();
  const route = location.hash.slice(1);
  const sectionPrecedente = espace.hidden ? connexion : espace;
  connexion.hidden = Boolean(utilisateur);
  espace.hidden = !utilisateur;

  if (!utilisateur) {
    if (route !== "connexion") history.replaceState(null, "", "#connexion");
    if (sectionPrecedente === espace) document.querySelector("#titre-connexion").focus();
    return;
  }

  if (!route || route === "connexion") history.replaceState(null, "", "#accueil");
  const destination = location.hash.slice(1);
  const page = pages.get(destination);
  const permission = page && autorise(page, utilisateur);

  document.querySelector("#profil").textContent = utilisateur.nom + " · " + roles[utilisateur.role];
  menu.replaceChildren();

  for (const [id, rubrique] of pages) {
    if (!autorise(rubrique, utilisateur)) continue;
    const lien = document.createElement("a");
    lien.href = "#" + id;
    lien.textContent = rubrique.titre;
    if (id === destination) lien.setAttribute("aria-current", "page");
    menu.append(lien);
  }

  const quitter = document.createElement("button");
  quitter.type = "button";
  quitter.textContent = "Se déconnecter";
  quitter.addEventListener("click", quitterSession);
  menu.append(quitter);

  titre.textContent = permission ? page.titre : (page ? "Accès refusé" : "Page introuvable");

  document.querySelector("#description").textContent = permission
    ? page.description || ""
    : (page ? "Votre rôle ne permet pas d’ouvrir cette rubrique." : "Choisissez une rubrique du menu.");

  titre.focus();
}

function quitterSession() {
  deconnecter();
  history.replaceState(null, "", "#connexion");
  afficherPage();
}

visibilite.addEventListener("click", () => {
  if (motDePasse.type === "text") {
    masquerMotDePasse();
  } else {
    motDePasse.type = "text";
    visibilite.setAttribute("aria-pressed", "true");
  }
});

// Les messages restent en français, quelle que soit la langue du navigateur.
for (const champ of document.querySelectorAll("input[required]")) {
  champ.addEventListener("input", () => {
    champ.setCustomValidity(
      champ.type !== "password" && champ.value && !champ.value.trim() ? "Renseignez ce champ." : "",
    );
  });

  champ.addEventListener("invalid", () => {
    if (champ.validity.valueMissing) champ.setCustomValidity("Renseignez ce champ.");
  });
}

formulaireConnexion.addEventListener("submit", async (event) => {
  event.preventDefault();
  const bouton = formulaireConnexion.querySelector('[type="submit"]');

  if (bouton.disabled) return;

  bouton.disabled = true;
  erreurConnexion.textContent = "";

  try {
    await connecter(formulaireConnexion.elements.identifiant.value.trim(), motDePasse.value);
    formulaireConnexion.reset();
    masquerMotDePasse();
    history.replaceState(null, "", "#accueil");
    afficherPage();
  } catch (erreur) {
    erreurConnexion.textContent = erreur.message === "identifiants"
      ? "Identifiant ou mot de passe incorrect."
      : "Service de connexion indisponible. Réessayez dans un instant.";

    motDePasse.value = "";
    masquerMotDePasse();
    motDePasse.focus();
  } finally {
    bouton.disabled = false;
  }
});

window.addEventListener("hashchange", afficherPage);
afficherPage();