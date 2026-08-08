import { useState } from "react";
import API from "../services/api";

function Sidebar({
  district,
  setDistrict,
  setMapUrls,
  setTop5,
  selectedLayer,
  setSelectedLayer,
  setAnalysis,
  setRootCause,
  setAffectedPopulation,
  setVulnerabilityAssessment,
  setCoolingRecommendation,
  setThermalEquality,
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


      console.log("Backend Response:", response.data);



      // Map URLs
      setMapUrls(response.data.maps || {});



      // Top 5 Hotspots
      setTop5(response.data.top5 || []);



      // Heat Metrics
      setAnalysis({

        averageLST: response.data.averageLST || 0,

        maxLST: response.data.maxLST || 0,

        ndvi: response.data.ndvi || 0,

        uhi: response.data.uhi || 0,

        heatScore: response.data.heatScore || 0,

      });



      // Root Cause
      setRootCause(
        response.data.rootCause || {}
      );



      // Population Risk
      setAffectedPopulation(
        response.data.affectedPopulation || {}
      );



      // ⭐ Vulnerability Assessment FIX
      setVulnerabilityAssessment(
        response.data.vulnerabilityAssessment || {}
      );



      // Cooling Recommendation
      setCoolingRecommendation(
        response.data.coolingRecommendation || {}
      );



      // Thermal Equality
      setThermalEquality(
        response.data.thermalEquality || {}
      );



      alert("Analysis Completed Successfully!");

    }


    catch(error){

      console.error(
        "Backend Error:",
        error
      );

      alert("Backend Connection Failed");

    }

  };



  return (

    <div
      style={{
        width:"320px",
        color:"white",
        padding:"20px",
        background:"#111827",
        overflowY:"auto",
        height:"100vh",
      }}
    >


      <h2>
        Analysis Controls
      </h2>



      <br />


      <label>
        State
      </label>


      <select

        style={{
          width:"100%",
          padding:"10px",
          borderRadius:"8px",
        }}

      >

        <option>
          Tamil Nadu
        </option>

      </select>




      <br/>
      <br/>



      <label>
        District
      </label>


      <select

        value={district}

        onChange={(e)=>
          setDistrict(e.target.value)
        }

        style={{
          width:"100%",
          padding:"10px",
          borderRadius:"8px",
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
        <option>Kancheepuram</option>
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
        <option>Sivaganga</option>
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




      <br/>
      <br/>



      <label>
        Analysis Type
      </label>


      <select

        value={analysisType}

        onChange={(e)=>
          setAnalysisType(e.target.value)
        }

        style={{
          width:"100%",
          padding:"10px",
          borderRadius:"8px",
        }}

      >

        <option>
          Current Analysis
        </option>

        <option>
          Future Analysis
        </option>

      </select>




      <br/>
      <br/>




      <label>
        Select Date
      </label>


      <input

        type="date"

        value={date}

        onChange={(e)=>
          setDate(e.target.value)
        }


        style={{
          width:"100%",
          padding:"10px",
          borderRadius:"8px",
        }}

      />




      <br/>
      <br/>




      <button

        onClick={generateAnalysis}

        style={{
          width:"100%",
          padding:"15px",
          background:"#2563eb",
          color:"white",
          border:"none",
          borderRadius:"10px",
          fontSize:"16px",
          cursor:"pointer",
        }}

      >

        Generate Heat Analysis

      </button>




      <br/>
      <br/>



      <h3>
        Layer Selection
      </h3>



      {
        [
          "LST",
          "UHI",
          "Heat Stress",
          "Hotspots",
          "Priority"
        ].map((layer)=>(


          <button

            key={layer}

            onClick={()=>
              setSelectedLayer(layer)
            }


            style={{

              width:"100%",

              padding:"10px",

              marginBottom:"10px",

              background:
              selectedLayer===layer
              ? "#2563eb"
              : "#374151",

              color:"white",

              border:"none",

              borderRadius:"8px",

              cursor:"pointer",

            }}

          >

            {layer}

          </button>


        ))
      }



    </div>

  );

}


export default Sidebar;