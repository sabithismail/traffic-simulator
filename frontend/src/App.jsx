import React, { useEffect, useState } from "react";
import Scene from "./components/Scene.jsx";
import CongestionLegend from "./components/CongestionLegend.jsx";
import { fetchNetwork, fetchPrediction } from "./api.js";

// Change this to any city OpenStreetMap recognises, e.g. "Moodbidri, India".
const CITY = "Mangaluru, India";

export default function App() {
  const [network, setNetwork] = useState(null);
  const [hour, setHour] = useState(8);
  const [prediction, setPrediction] = useState(null);

  useEffect(() => {
    fetchNetwork(CITY).then(setNetwork).catch(console.error);
  }, []);

  useEffect(() => {
    const dayOfWeek = new Date().getDay();
    fetchPrediction(hour, dayOfWeek).then(setPrediction).catch(console.error);
  }, [hour]);

  return (
    <div style={{ position: "relative", width: "100vw", height: "100vh" }}>
      <Scene network={network} congestionLevel={prediction?.congestion_level} city={CITY} />
      <CongestionLegend prediction={prediction} hour={hour} onHourChange={setHour} />
    </div>
  );
}
