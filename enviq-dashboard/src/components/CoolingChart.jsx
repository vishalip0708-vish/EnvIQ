function CoolingRecommendation({ coolingRecommendation }) {

  if (
    !coolingRecommendation ||
    !coolingRecommendation.strategies
  ) {
    return (
      <div
        style={{
          color: "white",
          textAlign: "center",
          padding: "40px",
        }}
      >
        Generate analysis to view AI recommendations.
      </div>
    );
  }

  return (

    <div
      style={{
        display: "grid",
        gridTemplateColumns: "repeat(auto-fit,minmax(320px,1fr))",
        gap: "25px",
        marginTop: "30px",
      }}
    >

      {coolingRecommendation.strategies.map((item, index) => (

        <div
          key={index}
          style={{
            background: "#111827",
            borderRadius: "18px",
            padding: "25px",
            border: "1px solid #2e3b55",
            transition: "0.3s",
          }}
        >

          <h2
            style={{
              color: "#22c55e",
              marginBottom: "20px",
            }}
          >
            🌿 {item.name}
          </h2>

          <p style={{color:"white"}}>
            🥶 Cooling Effect
          </p>

          <h3 style={{color:"#38bdf8"}}>
            {item.cooling} °C
          </h3>

          <hr />

          <p style={{color:"white"}}>
            ⭐ Priority
          </p>

          <h3 style={{color:"#facc15"}}>
            {item.priority}
          </h3>

          <hr />

          <p style={{color:"white"}}>
            💰 Cost
          </p>

          <h3 style={{color:"#34d399"}}>
            ₹ {item.cost}
          </h3>

          <hr />

          <p style={{color:"white"}}>
            ⏳ Timeline
          </p>

          <h3 style={{color:"#60a5fa"}}>
            {item.timeline}
          </h3>

        </div>

      ))}

    </div>

  );

}

export default CoolingRecommendation;