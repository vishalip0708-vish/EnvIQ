import { useState } from "react";
import "./App.css";

import Sidebar from "./components/Sidebar";
import MapView from "./components/MapView";
import StatsPanel from "./components/StatsPanel";


function App() {

  const [mapUrls, setMapUrls] = useState({});
  const [selectedLayer, setSelectedLayer] = useState("LST");
  const [top5, setTop5] = useState([]);

  const [district, setDistrict] = useState("Coimbatore");


  return (

    <div className="dashboard">


      {/* TOP HEADER */}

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

          <button className="active-btn">
            Current Analysis
          </button>


          <button>
            Future Scenario
          </button>


          <button>
            👤 Planner
          </button>


          <button>
            ❔ Help
          </button>


        </div>


      </header>




      {/* MAIN DASHBOARD */}


      <div className="dashboard-body">



        {/* LEFT */}

        <section className="left-panel">


          <Sidebar

            district={district}

            setDistrict={setDistrict}

            setMapUrls={setMapUrls}

            setTop5={setTop5}

            selectedLayer={selectedLayer}

            setSelectedLayer={setSelectedLayer}

          />


        </section>





        {/* CENTER MAP */}


        <section className="map-panel">


          <div className="panel-title">

            🗺 {district} District - Heat Map (LST)

          </div>



          <div className="map-container">


            <MapView

              mapUrls={mapUrls}

              selectedLayer={selectedLayer}

              district={district}

            />


          </div>



        </section>






        {/* RIGHT */}


        <section className="right-panel">


          <div className="panel-title">

            🔥 Top 5 Priority Hotspots

          </div>



          <StatsPanel

            top5={top5}

          />


        </section>



      </div>






      {/* BOTTOM METRICS */}


      <div className="bottom-cards">


        <div>
          🌡
          <h3>Average LST</h3>
          <p>38.6 °C</p>
        </div>


        <div>
          🔥
          <h3>Maximum LST</h3>
          <p>46.2 °C</p>
        </div>



        <div>
          🌳
          <h3>NDVI</h3>
          <p>0.68</p>
        </div>



        <div>
          🏙
          <h3>UHI Intensity</h3>
          <p>7.8 °C</p>
        </div>



        <div>
          📍
          <h3>Hotspots</h3>
          <p>{top5.length || 25}</p>
        </div>



      </div>



    </div>

  );

}


export default App;