import { MapContainer, TileLayer } from "react-leaflet";
import "leaflet/dist/leaflet.css";

function MapView({
  mapUrls,
  selectedLayer,
  district,
}) {

  console.log("Selected Layer:", selectedLayer);
  console.log("Map URLs:", mapUrls);

  const districtCenters = {
  Ariyalur: [11.1398, 79.0786],
  Chengalpattu: [12.6841, 79.9836],
  Chennai: [13.0827, 80.2707],
  Coimbatore: [11.0168, 76.9558],
  Cuddalore: [11.7447, 79.7680],
  Dharmapuri: [12.1211, 78.1582],
  Dindigul: [10.3673, 77.9803],
  Erode: [11.3410, 77.7172],
  Kallakurichi: [11.7380, 78.9630],
  Kanchipuram: [12.8342, 79.7036],
  Kanyakumari: [8.0883, 77.5385],
  Karur: [10.9601, 78.0766],
  Krishnagiri: [12.5266, 78.2137],
  Madurai: [9.9252, 78.1198],
  Mayiladuthurai: [11.1035, 79.6550],
  Nagapattinam: [10.7656, 79.8428],
  Namakkal: [11.2189, 78.1674],
  Nilgiris: [11.4102, 76.6950],
  Perambalur: [11.2333, 78.8833],
  Pudukkottai: [10.3833, 78.8000],
  Ramanathapuram: [9.3716, 78.8308],
  Ranipet: [12.9273, 79.3330],
  Salem: [11.6643, 78.1460],
  Sivagangai: [9.8470, 78.4836],
  Tenkasi: [8.9590, 77.3152],
  Thanjavur: [10.7867, 79.1378],
  Theni: [10.0104, 77.4768],
  Thoothukudi: [8.7642, 78.1348],
  Tiruchirappalli: [10.7905, 78.7047],
  Tirunelveli: [8.7139, 77.7567],
  Tirupathur: [12.4957, 78.5677],
  Tiruppur: [11.1085, 77.3411],
  Tiruvallur: [13.1439, 79.9089],
  Tiruvannamalai: [12.2253, 79.0747],
  Tiruvarur: [10.7725, 79.6368],
  Vellore: [12.9165, 79.1325],
  Viluppuram: [11.9390, 79.4861],
  Virudhunagar: [9.5851, 77.9570]
};

  let activeLayer = null;

  switch (selectedLayer) {

    case "LST":
      activeLayer = mapUrls?.LST;
      break;

    case "UHI":
      activeLayer = mapUrls?.UHI;
      break;

    case "Heat Stress":
      activeLayer = mapUrls?.["Heat Stress"];
      break;

    case "Hotspots":
      activeLayer = mapUrls?.Hotspots;
      break;

    case "Priority":
      activeLayer = mapUrls?.Priority;
      break;

    default:
      activeLayer = mapUrls?.LST;
  }

  return (
    <div
      style={{
        width: "100%",
        height: "100vh",
      }}
    >
      <MapContainer
        key={district}
        center={
          districtCenters[district] || [11.0168, 76.9558]
        }
        zoom={10}
        style={{
          width: "100%",
          height: "100%",
        }}
      >

        <TileLayer
          attribution="&copy; OpenStreetMap contributors"
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {activeLayer && (
          <TileLayer
            key={activeLayer}
            url={activeLayer}
            opacity={0.8}
            attribution="Google Earth Engine"
          />
        )}

      </MapContainer>
    </div>
  );
}

export default MapView;