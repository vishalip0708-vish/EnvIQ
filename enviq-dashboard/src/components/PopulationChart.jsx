import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
} from "chart.js";

import { Bar } from "react-chartjs-2";

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend
);

function PopulationChart({ affectedPopulation }) {

  if (!affectedPopulation) return null;

  // Population Risk Groups
  const labels = [
    "Children",
    "Adults",
    "Senior Citizens",
    "Outdoor Workers",
  ];

  const values = [
    Number(affectedPopulation["Children"] || 0),
    Number(affectedPopulation["Adults"] || 0),
    Number(affectedPopulation["Senior Citizens"] || 0),
    Number(affectedPopulation["Outdoor Workers"] || 0),
  ];

  // Dynamic bar colors
  const colors = values.map((value) => {
    if (value >= 80) return "#dc2626"; // Red
    if (value >= 60) return "#f97316"; // Orange
    if (value >= 40) return "#eab308"; // Yellow
    return "#22c55e"; // Green
  });

  const data = {
    labels,
    datasets: [
      {
        label: "Risk (%)",
        data: values,
        backgroundColor: colors,
        borderRadius: 10,
        borderSkipped: false,
        barThickness: 45,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,

    plugins: {
      legend: {
        display: false,
      },

      tooltip: {
        backgroundColor: "#1e293b",
        titleColor: "#ffffff",
        bodyColor: "#ffffff",

        callbacks: {
          label: function (context) {
            return context.parsed.y.toFixed(1) + "%";
          },
        },
      },
    },

    scales: {
      x: {
        ticks: {
          color: "#ffffff",
          font: {
            size: 13,
            weight: "bold",
          },
        },
        grid: {
          display: false,
        },
      },

      y: {
        beginAtZero: true,
        max: 100,

        ticks: {
          color: "#ffffff",
          stepSize: 20,
          callback: function (value) {
            return value + "%";
          },
        },

        grid: {
          color: "#374151",
        },
      },
    },
  };

  return (
    <div
      style={{
        background: "#111827",
        padding: "20px",
        borderRadius: "18px",
        marginTop: "20px",
      }}
    >
      <h2
        style={{
          color: "white",
          textAlign: "center",
          marginBottom: "20px",
        }}
      >
        👥 Population Risk Distribution
      </h2>

      <div
        style={{
          height: "320px",
        }}
      >
        <Bar
          data={data}
          options={options}
        />
      </div>
    </div>
  );
}

export default PopulationChart;