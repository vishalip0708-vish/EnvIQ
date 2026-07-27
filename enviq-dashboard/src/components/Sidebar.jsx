import { useState } from "react";
import API from "../services/api";

function Sidebar({
  district,
  setDistrict,
  setMapUrls,
  setTop5,
  selectedLayer,
  setSelectedLayer,
}) {
  const [analysisType, setAnalysisType] = useState("Current Analysis");
  const [date, setDate] = useState("");

  const generateAnalysis = async () => {
    try {
      const response = await API.get("/analyze", {
        params: {
          district: district,
        },
      });

      console.log(response.data);

      setMapUrls(response.data.maps);

      // Top 5 Hotspots
      setTop5(response.data.top5);

      alert("Analysis Completed Successfully!");
    } catch (error) {
      console.error(error);

      alert("Backend Connection Failed");
    }
  };

  return (
    <div
      style={{
        width: "320px",
        color: "white",
        padding: "20px",
        background: "#111827",
        overflowY: "auto",
        height: "100vh",
      }}
    >
      <h2>Analysis Controls</h2>

      <br />

      <label>State</label>
      <br />

      <select
        style={{
          width: "100%",
          padding: "10px",
          borderRadius: "8px",
        }}
      >
        <option>Tamil Nadu</option>
      </select>

      <br />
      <br />

      <label>District</label>
      <br />

      <select
        value={district}
        onChange={(e) => setDistrict(e.target.value)}
        style={{
          width: "100%",
          padding: "10px",
          borderRadius: "8px",
        }}
      >
        <option>Ariyalur</option>
        <option>Chengalpattu</option>
        <option>Chennai</option>
        <option>Coimbatore</option>
        <option>Cuddalore</option>
        <option>Dharmapuri</option>
        <option>Dindigul</option>
        <option>Erode</option>
        <option>Kallakurichi</option>
        <option>Kanchipuram</option>
        <option>Kanyakumari</option>
        <option>Karur</option>
        <option>Krishnagiri</option>
        <option>Madurai</option>
        <option>Mayiladuthurai</option>
        <option>Nagapattinam</option>
        <option>Namakkal</option>
        <option>Nilgiris</option>
        <option>Perambalur</option>
        <option>Pudukkottai</option>
        <option>Ramanathapuram</option>
        <option>Ranipet</option>
        <option>Salem</option>
        <option>Sivagangai</option>
        <option>Tenkasi</option>
        <option>Thanjavur</option>
        <option>Theni</option>
        <option>Thoothukudi</option>
        <option>Tiruchirappalli</option>
        <option>Tirunelveli</option>
        <option>Tirupathur</option>
        <option>Tiruppur</option>
        <option>Tiruvallur</option>
        <option>Tiruvannamalai</option>
        <option>Tiruvarur</option>
        <option>Vellore</option>
        <option>Viluppuram</option>
        <option>Virudhunagar</option>
        
      </select>

      <br />
      <br />

      <label>Analysis Type</label>
      <br />

      <select
        value={analysisType}
        onChange={(e) => setAnalysisType(e.target.value)}
        style={{
          width: "100%",
          padding: "10px",
          borderRadius: "8px",
        }}
      >
        <option>Current Analysis</option>
        <option>Future Analysis</option>
      </select>

      <br />
      <br />

      <label>Select Date</label>
      <br />

      <input
        type="date"
        value={date}
        onChange={(e) => setDate(e.target.value)}
        style={{
          width: "100%",
          padding: "10px",
          borderRadius: "8px",
        }}
      />

      <br />
      <br />

      <button
        onClick={generateAnalysis}
        style={{
          width: "100%",
          padding: "15px",
          background: "#2563eb",
          color: "white",
          border: "none",
          borderRadius: "10px",
          fontSize: "16px",
          cursor: "pointer",
        }}
      >
        Generate Heat Analysis
      </button>

      <br />
      <br />

      <h3>Layer Selection</h3>

      <button
        onClick={() => setSelectedLayer("LST")}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "10px",
          background:
            selectedLayer === "LST" ? "#2563eb" : "#374151",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
        }}
      >
        LST
      </button>

      <button
        onClick={() => setSelectedLayer("UHI")}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "10px",
          background:
            selectedLayer === "UHI" ? "#2563eb" : "#374151",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
        }}
      >
        UHI
      </button>

      <button
        onClick={() => setSelectedLayer("Heat Stress")}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "10px",
          background:
            selectedLayer === "Heat Stress"
              ? "#2563eb"
              : "#374151",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
        }}
      >
        Heat Stress
      </button>

      <button
        onClick={() => setSelectedLayer("Hotspots")}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "10px",
          background:
            selectedLayer === "Hotspots"
              ? "#2563eb"
              : "#374151",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
        }}
      >
        Hotspots
      </button>

      <button
        onClick={() => setSelectedLayer("Priority")}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "10px",
          background:
            selectedLayer === "Priority"
              ? "#2563eb"
              : "#374151",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
        }}
      >
        Priority
      </button>
    </div>
  );
}

export default Sidebar;