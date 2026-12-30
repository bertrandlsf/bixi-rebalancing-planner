// Checks the plan request: address called and error response refused.
import { afterEach, expect, test, vi } from "vitest";
import { requestPlan } from "./planClient";

afterEach(() => vi.unstubAllGlobals());

test("requests the plan from the right address", async () => {
  const fetchPlan = vi.fn().mockResolvedValue(Response.json({ routes: [] }));
  vi.stubGlobal("fetch", fetchPlan);

  await expect(requestPlan("https://api.example")).resolves.toEqual({ routes: [] });
  expect(fetchPlan.mock.calls[0]?.[0]).toBe("https://api.example/api/v1/plans");
});

test("reports an error response", async () => {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(null, { status: 500 })));

  await expect(requestPlan("https://api.example")).rejects.toThrow("500");
});
