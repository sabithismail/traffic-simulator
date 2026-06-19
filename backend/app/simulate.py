"""
A small, dependency-free vehicle simulation. Each "vehicle" is just a point
moving in a straight line between two random nodes in the road network, at
a random speed. It resets to a new random destination once it arrives.

This is intentionally simple: it is a stand-in for a full agent-based
traffic model (e.g. shortest-path routing + lane logic), which is flagged
as a future improvement in the README. For a first version, it is enough
to drive a convincing-looking, real-time 3D scene.
"""
import random

_vehicle_paths: dict = {}


def get_vehicle_state(network: dict, n: int, t: float) -> dict:
    nodes = {node["id"]: node for node in network["nodes"]}
    node_ids = list(nodes.keys())

    vehicles = []
    for i in range(n):
        key = f"v{i}"
        path = _vehicle_paths.get(key)

        if path is None or path["progress"] >= 1.0:
            a, b = random.sample(node_ids, 2)
            path = {"from": a, "to": b, "progress": 0.0, "speed": random.uniform(0.03, 0.10)}
            _vehicle_paths[key] = path

        path["progress"] = min(1.0, path["progress"] + path["speed"])
        a, b = nodes[path["from"]], nodes[path["to"]]
        x = a["x"] + (b["x"] - a["x"]) * path["progress"]
        y = a["y"] + (b["y"] - a["y"]) * path["progress"]
        vehicles.append({"id": key, "x": x, "y": y})

    return {"timestamp": t, "vehicles": vehicles}
