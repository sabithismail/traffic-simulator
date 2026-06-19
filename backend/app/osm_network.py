"""
Pulls a real, drivable road network for a city from OpenStreetMap (via the
osmnx library) and flattens it into plain {nodes, edges} JSON that the
React/Three.js frontend can render directly, with no GIS knowledge required
on the frontend side.
"""
import osmnx as ox


def get_city_network(place_name: str, dist: int = 5000) -> dict:
    """
    place_name: any string OSM's Nominatim geocoder understands, e.g.
                "Mangaluru, India" or "Manhattan, New York, USA".
    dist: radius in metres used for the fallback below (only matters for
          smaller places without a clean boundary polygon).
    """
    try:
        # Preferred path: fetch the network inside the place's actual
        # administrative boundary polygon.
        graph = ox.graph_from_place(place_name, network_type="drive")
    except TypeError:
        # Smaller cities/towns sometimes only exist as a point in OSM's
        # database, with no boundary polygon - Mangaluru is one of these.
        # Fall back to: geocode to a point, then grab everything within
        # `dist` metres of it. Less precise at the city's edges, but works
        # for any place name.
        graph = ox.graph_from_address(place_name, dist=dist, network_type="drive")

    # project_graph converts lat/lon (degrees) into a local metres-based
    # coordinate system. This matters because lat/lon degrees aren't equal
    # distances - 1 degree of longitude is a different real-world distance
    # near the equator vs. near the poles. Projecting first means the 3D
    # scene's geometry is actually proportional to the real city.
    graph = ox.project_graph(graph)

    nodes = [
        {"id": node_id, "x": data["x"], "y": data["y"]}
        for node_id, data in graph.nodes(data=True)
    ]

    edges = [
        {
            "source": u,
            "target": v,
            "length": data.get("length", 0),
            "road_type": str(data.get("highway", "unknown")),
        }
        for u, v, data in graph.edges(data=True)
    ]

    return {"nodes": nodes, "edges": edges}
