// Tous les textes affichés par la console.
import type { StopAction } from "./api/planTypes";

export const messages = {
  title: "Planificateur de rééquilibrage BIXI",
  networkTitle: "Réseau",
  planTitle: "Plan",
  aboutTitle: "À propos",
  loading: "Calcul du plan en cours. Le service peut prendre quelques secondes à se réveiller.",
  loadingFailed: "Impossible d'obtenir le plan. Vérifiez votre connexion, puis réessayez.",
  retry: "Réessayer",
  notAffiliated: "Projet étudiant indépendant, non affilié à BIXI Montréal.",
  mapCredit:
    '© <a href="https://www.openstreetmap.org/copyright">contributeurs d\'OpenStreetMap</a>',
  actions: { pickup: "Prendre", dropoff: "Déposer" } satisfies Record<StopAction, string>,
  formatTruck: (truckNumber: number, startLoad: number) =>
    `Camion ${truckNumber} (départ avec ${formatBikes(startLoad)})`,
  formatArrival: (arrivalMinute: number) => `minute ${arrivalMinute}`,
  formatLoad: (loadAfter: number) => `${formatBikes(loadAfter)} à bord ensuite`,
  formatBikes,
};

function formatBikes(bikeCount: number): string {
  return `${bikeCount} vélo${bikeCount > 1 ? "s" : ""}`;
}
