function AffectedPopulation({ affectedPopulation }) {

  if (!affectedPopulation) return null;

  return (

    <section
      style={{
        background: "#0f172a",
        color: "white",
        padding: "40px",
        marginTop: "20px",
        borderRadius: "15px",
      }}
    >

      <h2>
        🏢 Vulnerability Assessment
      </h2>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(220px,1fr))",
          gap: "20px",
          marginTop: "25px",
        }}
      >

        <div className="info-card">
          <h3>🏠 Residential Areas</h3>
          <p>{affectedPopulation["Residential Areas"]}%</p>
        </div>

        <div className="info-card">
          <h3>🏫 Schools</h3>
          <p>{affectedPopulation["Schools"]}%</p>
        </div>

        <div className="info-card">
          <h3>🏥 Hospitals</h3>
          <p>{affectedPopulation["Hospitals"]}%</p>
        </div>

        <div className="info-card">
          <h3>🏭 Industries</h3>
          <p>{affectedPopulation["Industries"]}%</p>
        </div>

        <div className="info-card">
          <h3>⚠ Overall Risk Level</h3>
          <p>{affectedPopulation["Overall Risk Level"]}</p>
        </div>

      </div>

    </section>

  );

}

export default AffectedPopulation;