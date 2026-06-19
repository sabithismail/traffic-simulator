import React from "react";
import { Canvas } from "@react-three/fiber";
import { OrbitControls } from "@react-three/drei";
import RoadNetwork from "./RoadNetwork.jsx";
import Vehicles from "./Vehicles.jsx";

export default function Scene({ network, congestionLevel, city }) {
  return (
    <Canvas camera={{ position: [0, 60, 60], fov: 50 }} style={{ background: "#0a0e17" }}>
      <ambientLight intensity={0.4} />
      <directionalLight position={[20, 40, 20]} intensity={0.8} />
      <RoadNetwork network={network} congestionLevel={congestionLevel} />
      <Vehicles city={city} />
      <OrbitControls />
    </Canvas>
  );
}
