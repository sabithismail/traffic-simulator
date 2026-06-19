import React from "react";

export default function CongestionLegend({ prediction, hour, onHourChange }) {
  return (
    <div className="legend">
      <h2>3D Traffic Congestion Simulator</h2>
      <label>
        Hour of day: {hour}:00
        <input
          type="range"
          min="0"
          max="23"
          value={hour}
          onChange={(e) => onHourChange(Number(e.target.value))}
        />
      </label>
      {prediction && (
        <p>
          Predicted speed: <strong>{prediction.predicted_speed}</strong>
          {" — congestion: "}
          <strong className={`level-${prediction.congestion_level}`}>
            {prediction.congestion_level}
          </strong>
        </p>
      )}
    </div>
  );
}
