// Format of a plan received from the API.
export type StopAction = "pickup" | "dropoff";

export interface StationLocation {
  name: string;
  latitude: number;
  longitude: number;
}

export interface RouteStop {
  station: StationLocation;
  action: StopAction;
  bike_count: number;
  arrival_minute: number;
  load_after: number;
}

export interface TruckRoute {
  truck_number: number;
  start_load: number;
  stops: RouteStop[];
}

export interface PlanMetrics {
  distance_km: number;
  duration_minutes: number;
  bikes_moved: number;
  stations_fixed: number;
  stations_skipped: number;
}

export interface RebalancingPlan {
  routes: TruckRoute[];
  metrics: PlanMetrics;
  baseline_metrics: PlanMetrics;
  skipped_stations: StationLocation[];
  assumptions: string[];
  data_credit: string;
  computed_in_ms: number;
}
