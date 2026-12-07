const etapes=[
["J0","Intégration dans Blobora Portal","À réaliser"],
["J1","Identité, rôles et permissions","À cadrer"],
["J2","Contrôle de piste et sessions de course","Spécification existante · réalisation à établir"],
["J3","Inventaire du matériel","À venir"],
["J4","Catalogue physique et données géométriques","Consolidation en cours"],
["J5","Builder de circuits 2D","À venir"],
["J6","Stock et partage des circuits","À venir"],
["J7","Ergonomie 2D et tactile","À venir"],
["J8","Visualisation 3D","À étudier"],
["J9","Relief et environnement réel","À étudier"],
["J10","Échange et interopérabilité","À étudier"],
["J11","Génération locale de circuits","À étudier"],
["J12","Gestion associative","À étudier"],
["J13","Simulation et fonctions avancées","À étudier"]
];
const liste=document.querySelector("#milestones");
if(liste){for(const [id,nom,etat] of etapes){const li=document.createElement("li");const code=document.createElement("strong");code.textContent=id;const titre=document.createElement("span");titre.textContent=nom;const statut=document.createElement("small");statut.textContent=etat;li.append(code,titre,statut);liste.append(li);}}
