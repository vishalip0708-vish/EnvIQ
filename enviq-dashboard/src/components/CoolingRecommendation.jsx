import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";

import { Doughnut } from "react-chartjs-2";

ChartJS.register(
  ArcElement,
  Tooltip,
  Legend
);

function CoolingChart({ coolingRecommendation }) {

  if (
    !coolingRecommendation ||
    !coolingRecommendation["Recommended Interventions"]
  ) {
    return null;
  }

  const interventions =
    coolingRecommendation["Recommended Interventions"];

  // Dynamic values
  const values = interventions.map((_, index) => {
    if (index === 0) return 40;
    if (index === 1) return 30;
    if (index === 2) return 20;
    return 10;
  });

  const colors = [
    "#22c55e",
    "#3b82f6",
    "#f59e0b",
    "#ef4444",
    "#8b5cf6",
    "#06b6d4",
  ];

  const data = {
    labels: interventions,
    datasets: [
      {
        data: values,
        backgroundColor: colors.slice(0, interventions.length),
        borderColor: "#1f2937",
        borderWidth: 2,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    cutout: "60%",

    plugins: {

      legend: {

        position: "bottom",

        labels: {
          color: "white",
          padding: 18,
          font: {
            size: 13,
          },
        },

      },

      tooltip: {
        callbacks: {
          label: function (context) {
            return (
              context.label +
              " : " +
              context.parsed +
              "%"
            );
          },
        },
      },

    },
  };

  return (
    <div
      style={{
        background: "#111827",
        borderRadius: "15px",
        padding: "20px",
        marginTop: "20px",
        boxShadow: "0 0 15px rgba(0,0,0,0.3)",
      }}
    >
      <h2
        style={{
          textAlign: "center",
          color: "white",
          marginBottom: "15px",
        }}
      >
        🌿 Recommended Cooling Interventions
      </h2>

      <div
        style={{
          width: "280px",
          height: "280px",
          margin: "auto",
        }}
      >
        <Doughnut
          data={data}
          options={options}
        />
      </div>

      <p
        style={{
          color: "#cbd5e1",
          textAlign: "center",
          marginTop: "18px",
          fontSize: "14px",
        }}
      >
        Priority :
        <b style={{ color: "#22c55e" }}>
          {" "}
          {coolingRecommendation.Priority}
        </b>
      </p>

      <p
        style={{
          color: "#cbd5e1",
          textAlign: "center",
          fontSize: "14px",
        }}
      >
        Expected Cooling :
        <b style={{ color: "#38bdf8" }}>
          {" "}
          {coolingRecommendation["Expected Temperature Reduction"]}
        </b>
      </p>

      <p
        style={{
          color: "#cbd5e1",
          textAlign: "center",
          fontSize: "14px",
        }}
      >
        Timeline :
        <b style={{ color: "#facc15" }}>
          {" "}
          {coolingRecommendation["Implementation Time"]}
        </b>
      </p>
    </div>
  );
}

export default CoolingChart;