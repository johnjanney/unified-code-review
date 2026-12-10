// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { api, type Vehicle } from "./api";

function App() {
  const [vehicles, setVehicles] = useState<Vehicle[] | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Vehicle[]>("/vehicles").then(setVehicles, () => setError("Could not load vehicles. Are you signed in?"));
  }, []);

  if (error) return <p role="alert">{error}</p>;
  if (!vehicles) return <p>Loading…</p>;
  return (
    <main>
      <h1>Vehicles</h1>
      <table>
        <thead><tr><th>Plate</th><th>Vehicle</th><th>Odometer</th></tr></thead>
        <tbody>
          {vehicles.map((v) => (
            <tr key={v.id}>
              <td>{v.plate}</td>
              <td>{[v.make, v.model].filter(Boolean).join(" ") || v.vin}</td>
              <td>{v.odometerKm.toLocaleString()} km</td>
            </tr>
          ))}
        </tbody>
      </table>
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<App />);
