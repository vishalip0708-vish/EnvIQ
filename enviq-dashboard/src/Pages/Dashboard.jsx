import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";
import MapView from "../components/MapView";
import RightPanel from "../components/StatsPanel";
import StatsCards from "../components/StatsCards";

function Dashboard() {
  return (
    <>
      <Navbar />

      <div className="main-layout">

        <Sidebar />

        <MapView />

        <RightPanel />

      </div>

      <StatsCards />
    </>
  );
}

export default Dashboard;