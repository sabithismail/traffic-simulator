import React, { useEffect, useState } from "react";
import { fetchVehicleState } from "../api.js";

const SCALE = 0.02;
const POLL_MS = 600;

export default function Vehicles({ city }) {
  const [vehicles, setVehicles] = useState([]);

  useEffect(() => {
    let active = true;

    const tick = async () => {
      try {
        const state = await fetchVehicleState(city);
        if (active) setVehicles(state.vehicles);
      } catch (err) {
        console.error("Failed to fetch vehicle state", err);
      }
    };

    tick();
    const interval = setInterval(tick, POLL_MS);
    return () => {
      active = false;
      clearInterval(interval);
    };
  }, [city]);

  return (
    <group>
      {vehicles.map((v) => (
        <mesh key={v.id} position={[v.x * SCALE, 0.3, v.y * SCALE]}>
          <sphereGeometry args={[0.15, 12, 12]} />
          <meshStandardMaterial color="#ffd700" emissive="#ffd700" emissiveIntensity={0.6} />
        </mesh>
      ))}
    </group>
  );
}
