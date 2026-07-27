function StatsPanel({ top5 }) {
  return (
    <div
      style={{
        padding: "20px",
        color: "white",
        background: "#111827",
        height: "100vh",
        overflowY: "auto",
      }}
    >
      <h2>🔥 Top 5 Heat Hotspots</h2>

      {!top5 || top5.length === 0 ? (
        <p>No hotspot data available</p>
      ) : (
        top5.map((item, index) => (
          <div
            key={index}
            style={{
              background: "#1f2937",
              padding: "15px",
              marginBottom: "12px",
              borderRadius: "10px",
              borderLeft: "5px solid #ef4444",
            }}
          >
            <h3>#{index + 1}</h3>

            <p>
              📍 <b>Area:</b> {item.name}
            </p>

            <p>
              🌡 <b>Temperature:</b> {item.temperature} °C
            </p>

            <p>
              📌 <b>Latitude:</b> {item.latitude.toFixed(5)}
            </p>

            <p>
              📌 <b>Longitude:</b> {item.longitude.toFixed(5)}
            </p>
          </div>
        ))
      )}
    </div>
  );
}

export default StatsPanel;