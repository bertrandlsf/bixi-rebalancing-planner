// Liste ordonnée des arrêts d'un camion.
import type { TruckRoute } from "../api/planTypes";
import { messages } from "../messages";

export function StopList({ route }: { route: TruckRoute }) {
  return (
    <section>
      <h3>{messages.formatTruck(route.truck_number, route.start_load)}</h3>
      <ol>
        {route.stops.map((stop) => (
          <li key={stop.station.name}>
            {stop.station.name} : {messages.actions[stop.action]}{" "}
            {messages.formatBikes(stop.bike_count)}, {messages.formatArrival(stop.arrival_minute)},{" "}
            {messages.formatLoad(stop.load_after)}
          </li>
        ))}
      </ol>
    </section>
  );
}
