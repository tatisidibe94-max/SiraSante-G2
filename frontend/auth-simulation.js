// Adaptateur de démonstration. Les comptes et la session vivent dans cet onglet.
export const roles = Object.freeze({
  ACCUEIL: "Agent d’accueil",
  CAISSIER: "Caissier",
  MEDECIN_CHEF: "Médecin-chef",
});

const comptes = new Map();
let utilisateur = null;

async function calculerEmpreinte(motDePasse, sel) {
  const cle = await crypto.subtle.importKey(
    "raw", new TextEncoder().encode(motDePasse), "PBKDF2", false, ["deriveBits"],
  );

  const bits = await crypto.subtle.deriveBits(
    { name: "PBKDF2", salt: sel, iterations: 600000, hash: "SHA-256" },
    cle, 256,
  );

  return new Uint8Array(bits);
}

// Trois comptes fictifs sont fournis sous forme d'empreintes uniquement.
for (const [identifiant, nom, role, sel, empreinte] of [
  ["accueil.demo", "Accueil Démo", "ACCUEIL", "d14ea8284a351fa23ae5534a9f3aa440", "f6f3ddfdbbb8a56d6c7f76c758cd60554482f1d6e091530783a13a2400f067aa"],
  ["chef.demo", "Médecin Démo", "MEDECIN_CHEF", "7a4cc4058979e4707f746405f4fe2e02", "4ec698508ebd38999ce5a32f28479df2657d13c9eca46b652a880162f709c854"],
  ["caisse.demo", "Caisse Démo", "CAISSIER", "f3ca4421bae4fd336b3e396bc2ac3926", "17d4098bc3ef36fb1d2ce1b81bd51f98add7a9d7873b67fd379b29f3348b6e0b"],
]) {
  const decoder = (hex) => Uint8Array.from(hex.match(/../g), (octet) => parseInt(octet, 16));

  comptes.set(identifiant, {
    profil: { identifiant, nom, role }, sel: decoder(sel), empreinte: decoder(empreinte),
  });
}

export async function connecter(identifiant, motDePasse) {
  const compte = comptes.get(identifiant);

  if (compte) {
    const empreinte = await calculerEmpreinte(motDePasse, compte.sel);

    if (empreinte.every((octet, index) => octet === compte.empreinte[index])) {
      utilisateur = Object.freeze({ ...compte.profil });
      return utilisateur;
    }
  }

  throw new Error("identifiants");
}

export function lireSession() {
  return utilisateur;
}

export function deconnecter() {
  utilisateur = null;
}