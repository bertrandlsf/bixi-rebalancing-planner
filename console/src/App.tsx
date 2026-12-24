// Page du squelette : carte, liste d'arrêts et mentions, sans mise en page finale.
import { useEffect, useState } from "react";
import { requestPlan } from "./api/planClient";
import type { RebalancingPlan } from "./api/planTypes";
import { PlanMap } from "./components/PlanMap";
import { StopList } from "./components/StopList";
import { messages } from "./messages";

type PlanState =
  | { status: "loading" }
  | { status: "failed" }
  | { status: "ready"; plan: RebalancingPlan };

export function App() {
  const [planState, setPlanState] = useState<PlanState>({ status: "loading" });
  const [attempt, setAttempt] = useState(1);

  useEffect(() => {
    const controller = new AbortController();
    requestPlan(import.meta.env.VITE_API_BASE_URL, controller.signal)
      .then((plan) => setPlanState({ status: "ready", plan }))
      .catch(() => {
        if (!controller.signal.aborted) setPlanState({ status: "failed" });
      });
    return () => controller.abort();
  }, [attempt]);

  const retry = () => {
    setPlanState({ status: "loading" });
    setAttempt(attempt + 1);
  };

  return (
    <main>
      <h1>{messages.title}</h1>
      {planState.status === "loading" && <p role="status">{messages.loading}</p>}
      {planState.status === "failed" && (
        <p role="alert">
          {messages.loadingFailed} <button onClick={retry}>{messages.retry}</button>
        </p>
      )}
      {planState.status === "ready" && <PlanView plan={planState.plan} />}
    </main>
  );
}

function PlanView({ plan }: { plan: RebalancingPlan }) {
  return (
    <>
      {plan.assumptions.map((assumption) => (
        <p key={assumption} className="notice">
          {assumption}
        </p>
      ))}
      <h2>{messages.networkTitle}</h2>
      <PlanMap routes={plan.routes} />
      <h2>{messages.planTitle}</h2>
      {plan.routes.map((route) => (
        <StopList key={route.truck_number} route={route} />
      ))}
      <h2>{messages.aboutTitle}</h2>
      <p>{messages.notAffiliated}</p>
      <p>{plan.data_credit}</p>
    </>
  );
}
