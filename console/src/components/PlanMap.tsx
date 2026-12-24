// Carte des tournées, une ligne par camion et un point par arrêt.
import type { LatLngTuple } from "leaflet";
import { CircleMarker, MapContainer, Polyline, Popup, TileLayer } from "react-leaflet";
import type { StationLocation, TruckRoute } from "../api/planTypes";
import { messages } from "../messages";

const MONTREAL_CENTER: LatLngTuple = [45.513, -73.571];
const TILE_URL = "https://tile.openstreetmap.org/{z}/{x}/{y}.png";

const readPosition = (station: StationLocation): LatLngTuple => [
  station.latitude,
  station.longitude,
];

export function PlanMap({ routes }: { routes: TruckRoute[] }) {
  return (
    <MapContainer center={MONTREAL_CENTER} zoom={13} className="map">
      <TileLayer url={TILE_URL} attribution={messages.mapCredit} />
      {routes.map((route) => (
        <Polyline
          key={route.truck_number}
          positions={route.stops.map((stop) => readPosition(stop.station))}
        />
      ))}
      {routes.flatMap((route) =>
        route.stops.map((stop) => (
          <CircleMarker key={stop.station.name} center={readPosition(stop.station)} radius={10}>
            <Popup>
              {stop.station.name} : {messages.actions[stop.action]}{" "}
              {messages.formatBikes(stop.bike_count)}
            </Popup>
          </CircleMarker>
        )),
      )}
    </MapContainer>
  );
}
