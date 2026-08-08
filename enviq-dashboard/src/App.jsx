import { useState } from "react";
import "./App.css";

import Sidebar from "./components/Sidebar";
import MapView from "./components/MapView";
import StatsPanel from "./components/StatsPanel";

import RootCause from "./components/RootCause";
import RootCauseChart from "./components/RootCauseChart";

import PopulationChart from "./components/PopulationChart";

import Vulnerability from "./components/Vulnerability";

import CoolingRecommendation from "./components/CoolingRecommendation";

import AIChatbot from "./components/AIChatbot";


function App() {


  const [mapUrls, setMapUrls] = useState({});

  const [selectedLayer, setSelectedLayer] = useState("LST");

  const [top5, setTop5] = useState([]);

  const [district, setDistrict] = useState("Coimbatore");



  const [analysis, setAnalysis] = useState({

    averageLST:0,

    maxLST:0,

    ndvi:0,

    uhi:0,

    heatScore:0,

  });



  const [rootCause, setRootCause] = useState({});


  const [affectedPopulation, setAffectedPopulation] = useState({});


  const [vulnerabilityAssessment, setVulnerabilityAssessment] = useState({});


  const [coolingRecommendation, setCoolingRecommendation] = useState({});


  const [thermalEquality, setThermalEquality] = useState({});




  const scrollToSection = (id)=>{

    document
    .getElementById(id)
    ?.scrollIntoView({

      behavior:"smooth",

      block:"start",

    });

  };




return (

<div className="dashboard">



<header className="top-header">


<div className="brand">

<h1>
🌍 EnvIQ
</h1>

<span>
Urban Heat Intelligence & Decision Support Platform
</span>


</div>



<div className="header-buttons">


<button onClick={()=>scrollToSection("dashboard")}>
🏠 Dashboard
</button>


<button onClick={()=>scrollToSection("risk")}>
🔥 Risk Analysis
</button>


<button onClick={()=>scrollToSection("root")}>
📊 Root Cause
</button>


<button onClick={()=>scrollToSection("vulnerability")}>
🏙️ Vulnerability
</button>


<button onClick={()=>scrollToSection("recommendation")}>
🌿 Recommendations
</button>


<button onClick={()=>scrollToSection("chat")}>
🤖 AI Assistant
</button>


</div>


</header>





<section id="dashboard">



<div className="dashboard-body">



<section className="left-panel">


<Sidebar


district={district}

setDistrict={setDistrict}

setMapUrls={setMapUrls}

setTop5={setTop5}

selectedLayer={selectedLayer}

setSelectedLayer={setSelectedLayer}

setAnalysis={setAnalysis}

setRootCause={setRootCause}

setAffectedPopulation={setAffectedPopulation}

setVulnerabilityAssessment={
setVulnerabilityAssessment
}

setCoolingRecommendation={
setCoolingRecommendation
}

setThermalEquality={
setThermalEquality
}


/>


</section>





<section className="map-panel">


<div className="panel-title">

🗺 {district} District - Heat Map

</div>



<div className="map-container">


<MapView

mapUrls={mapUrls}

selectedLayer={selectedLayer}

district={district}

/>


</div>


</section>





<section className="right-panel">


<div className="panel-title">

🔥 Top 5 Priority Hotspots

</div>



<StatsPanel

top5={top5}

/>


</section>



</div>






<div className="bottom-cards">



<div>

🌡

<h3>
Average LST
</h3>

<p>
{analysis.averageLST.toFixed(2)}°C
</p>

</div>




<div>

🔥

<h3>
Maximum LST
</h3>

<p>
{analysis.maxLST.toFixed(2)}°C
</p>

</div>




<div>

🌳

<h3>
NDVI
</h3>

<p>
{analysis.ndvi.toFixed(2)}
</p>

</div>




<div>

🏙

<h3>
UHI
</h3>

<p>
{analysis.uhi.toFixed(2)}°C
</p>

</div>




<div>

📍

<h3>
Hotspots
</h3>

<p>
{top5.length}
</p>

</div>



</div>



</section>








<section id="risk" className="analysis-section">


<h2 className="section-title">

🔥 Urban Heat Risk Analysis

</h2>



<PopulationChart

affectedPopulation={affectedPopulation}

/>


</section>








<section id="root" className="analysis-section">


<h2 className="section-title">

📊 Root Cause Analysis

</h2>



<RootCauseChart

rootCause={rootCause}

/>



<RootCause

rootCause={rootCause}

/>



</section>








<section id="vulnerability" className="analysis-section">


<h2 className="section-title">

🏙️ Vulnerability Assessment

</h2>



<Vulnerability

vulnerabilityAssessment={
vulnerabilityAssessment
}

/>



</section>








<section id="recommendation" className="analysis-section">


<h2 className="section-title">

🌿 Cooling Recommendations

</h2>



<CoolingRecommendation

coolingRecommendation={
coolingRecommendation
}

/>



</section>








<section id="chat" className="analysis-section">


<h2 className="section-title">

🤖 EnvIQ AI Assistant

</h2>



<AIChatbot


district={district}


analysis={analysis}


rootCause={rootCause}


affectedPopulation={
affectedPopulation
}



coolingRecommendation={
coolingRecommendation
}



top5={top5}



/>



</section>




</div>


);


}


export default App;