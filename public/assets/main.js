/* Orion Protect – scripts du site */

/* ====== RÉGLAGE DU FORMULAIRE ======
   1) Créez une clé gratuite sur https://web3forms.com (avec l'adresse qui doit recevoir les devis)
   2) Collez-la ci-dessous à la place du texte entre guillemets. */
var WEB3FORMS_KEY = "105fc717-8729-4640-b6b1-6714f2c6be9d";

(function () {
  "use strict";

  /* Menu mobile */
  var burger = document.getElementById("burger");
  var nav = document.getElementById("nav");
  if (burger && nav) {
    var setMenu = function (open) {
      nav.classList.toggle("open", open);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    };
    burger.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
    window.addEventListener("resize", function () { if (window.innerWidth > 860) setMenu(false); });
  }

  /* FAQ : une seule réponse ouverte à la fois */
  var qs = document.querySelectorAll(".q");
  qs.forEach(function (d) {
    d.addEventListener("toggle", function () {
      if (d.open) qs.forEach(function (o) { if (o !== d) o.open = false; });
    });
  });

  /* Formulaire de devis */
  var form = document.getElementById("devis");
  if (!form) return;
  var status = document.getElementById("status");
  var btn = document.getElementById("send");

  function show(kind, msg) {
    status.className = "status " + kind;
    status.textContent = msg;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var nom = form.nom.value.trim();
    var contact = form.contact.value.trim();
    var ok = true;
    [form.nom, form.contact].forEach(function (f) {
      var bad = !f.value.trim();
      f.closest(".field").classList.toggle("err", bad);
      if (bad) ok = false;
    });
    if (!ok) {
      show("ko", "Merci d’indiquer votre nom et un e-mail ou un téléphone pour que nous puissions vous répondre.");
      (!nom ? form.nom : form.contact).focus();
      return;
    }
    if (form.botcheck.value) return; /* anti-spam : champ piège rempli par un robot */

    if (!WEB3FORMS_KEY || WEB3FORMS_KEY.indexOf("COLLER_") === 0) {
      show("ko", "Le formulaire n’est pas encore activé. En attendant, écrivez-nous à contact@orionprotect.fr ou appelez le 06.76.16.88.91.");
      return;
    }

    var services = Array.prototype.map.call(form.querySelectorAll('input[name="service"]:checked'), function (i) { return i.value; });
    var veh = (form.marque.value.trim() + " " + form.modele.value.trim()).trim();
    var payload = {
      access_key: WEB3FORMS_KEY,
      subject: "Demande de devis – " + (services.join(" + ") || "service non précisé") + (veh ? " – " + veh : "") + " – " + nom,
      from_name: "Site Orion Protect",
      "Service souhaité": services.join(", ") || "Non précisé",
      "Marque": form.marque.value.trim() || "-",
      "Modèle": form.modele.value.trim() || "-",
      "Nom": nom,
      "E-mail ou téléphone": contact,
      "Besoin": form.besoin.value.trim() || "-",
      botcheck: ""
    };
    if (/^\S+@\S+\.\S+$/.test(contact)) payload.email = contact; /* permet de répondre directement au client */

    btn.disabled = true;
    var label = btn.textContent;
    btn.textContent = "Envoi en cours…";
    show("", "");
    status.className = "status";

    fetch("https://api.web3forms.com/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j.success, j: j }; }); })
      .then(function (res) {
        if (res.ok) {
          form.reset();
          show("ok", "Merci, votre demande est bien envoyée. Nous vous répondons dans les 24 heures.");
        } else {
          throw new Error((res.j && res.j.message) || "erreur");
        }
      })
      .catch(function () {
        show("ko", "L’envoi a échoué. Réessayez, ou écrivez-nous à contact@orionprotect.fr / 06.76.16.88.91.");
      })
      .then(function () { btn.disabled = false; btn.textContent = label; });
  });

  [form.nom, form.contact].forEach(function (f) {
    f.addEventListener("input", function () { f.closest(".field").classList.remove("err"); });
  });
})();

/* Carrousel des avis Google */
(function () {
  "use strict";
  var track = document.querySelector(".avis-track");
  if (!track) return;
  var step = function (dir) {
    var card = track.querySelector(".avis-card");
    var gap = parseFloat(getComputedStyle(track).columnGap) || 0;
    var w = card ? card.getBoundingClientRect().width + gap : track.clientWidth;
    track.scrollBy({ left: dir * w, behavior: "smooth" });
  };
  var prev = document.querySelector(".avis-prev");
  var next = document.querySelector(".avis-next");
  if (prev) prev.addEventListener("click", function () { step(-1); });
  if (next) next.addEventListener("click", function () { step(1); });
})();

