// Requests a plan from the service.
import type { RebalancingPlan } from "./planTypes";

export async function requestPlan(
  apiBaseUrl: string,
  signal?: AbortSignal,
): Promise<RebalancingPlan> {
  const response = await fetch(`${apiBaseUrl}/api/v1/plans`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ scenario: "live" }),
    signal,
  });
  if (!response.ok) throw new Error(`Service responded with ${response.status}`);
  return response.json();
}
