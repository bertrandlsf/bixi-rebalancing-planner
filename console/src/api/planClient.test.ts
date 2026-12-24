// Vérifie la demande de plan : adresse appelée et refus d'une réponse en erreur.
import { afterEach, expect, test, vi } from "vitest";
import { requestPlan } from "./planClient";

afterEach(() => vi.unstubAllGlobals());

test("demande le plan à la bonne adresse", async () => {
  const fetchPlan = vi.fn().mockResolvedValue(Response.json({ routes: [] }));
  vi.stubGlobal("fetch", fetchPlan);

  await expect(requestPlan("https://api.example")).resolves.toEqual({ routes: [] });
  expect(fetchPlan.mock.calls[0]?.[0]).toBe("https://api.example/api/v1/plans");
});

test("signale une réponse en erreur", async () => {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(null, { status: 500 })));

  await expect(requestPlan("https://api.example")).rejects.toThrow("500");
});
