const API_BASE = "http://localhost:8000";

export async function fetchNetwork(city) {
  const res = await fetch(`${API_BASE}/api/network?city=${encodeURIComponent(city)}`);
  if (!res.ok) throw new Error(`Network fetch failed: ${res.status}`);
  return res.json();
}

export async function fetchPrediction(hour, dayOfWeek) {
  const res = await fetch(`${API_BASE}/api/predict?hour=${hour}&day_of_week=${dayOfWeek}`);
  if (!res.ok) throw new Error(`Prediction fetch failed: ${res.status}`);
  return res.json();
}

export async function fetchVehicleState(city, n = 40) {
  const res = await fetch(`${API_BASE}/api/vehicles/state?city=${encodeURIComponent(city)}&n=${n}`);
  if (!res.ok) throw new Error(`Vehicle state fetch failed: ${res.status}`);
  return res.json();
}
