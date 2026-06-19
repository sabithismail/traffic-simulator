import React, { useMemo } from "react";
import { Line } from "@react-three/drei";

// Real road networks span kilometres; scaling down keeps the whole city
// visible in a normal camera frustum without flying the camera miles away.
const SCALE = 0.02;

const CONGESTION_COLOR = {
  low: "#3ddc84",
  medium: "#f5c542",
  high: "#ff4d4d",
};

export default function RoadNetwork({ network, congestionLevel = "low" }) {
  const segments = useMemo(() => {
    if (!network) return [];
    const nodeMap = {};
    network.nodes.forEach((n) => (nodeMap[n.id] = n));

    return network.edges
      .map((e) => {
        const a = nodeMap[e.source];
        const b = nodeMap[e.target];
        if (!a || !b) return null;
        return [
          [a.x * SCALE, 0, a.y * SCALE],
          [b.x * SCALE, 0, b.y * SCALE],
        ];
      })
      .filter(Boolean);
  }, [network]);

  const color = CONGESTION_COLOR[congestionLevel] || CONGESTION_COLOR.low;

  return (
    <group>
      {segments.map((points, i) => (
        <Line key={i} points={points} color={color} lineWidth={1.5} />
      ))}
    </group>
  );
}
