import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";

import { Pie } from "react-chartjs-2";


ChartJS.register(
  ArcElement,
  Tooltip,
  Legend
);



function RootCauseChart({ rootCause }) {


  if (
    !rootCause ||
    Object.keys(rootCause).length === 0
  ) {
    return null;
  }



  const distribution =
    rootCause["Root Cause Distribution"];



  if (
    !distribution ||
    Object.keys(distribution).length === 0
  ) {
    return null;
  }



  console.log(
    "ROOT CAUSE DISTRIBUTION:",
    distribution
  );



  const labels =
    Object.keys(distribution);



  const values =
    Object.values(distribution);



  const colors = [

    "#ef4444",
    "#f59e0b",
    "#22c55e",
    "#3b82f6",
    "#8b5cf6",
    "#06b6d4",
    "#ec4899"

  ];




  const data = {


    labels: labels,


    datasets: [

      {

        label:
        "Root Cause Contribution (%)",


        data: values,


        backgroundColor:
        colors.slice(
          0,
          labels.length
        ),


        borderWidth: 3,


        borderColor:
        "#111827",


        hoverOffset: 15,

      }

    ]

  };





  const options = {


    responsive: true,


    maintainAspectRatio:false,



    plugins:{



      legend:{


        position:"bottom",



        labels:{


          color:"white",


          font:{


            size:13,


            weight:"bold"

          },


          padding:18


        }


      },





      tooltip:{


        callbacks:{


          label:function(context){


            return (

              context.label
              +
              " : "
              +
              context.raw
              +
              "%"

            );


          }


        }


      }


    }


  };






  return (



    <div

      style={{

        background:"#111827",

        borderRadius:"20px",

        padding:"25px",

        marginTop:"25px",

        boxShadow:
        "0 10px 25px rgba(0,0,0,0.35)"

      }}


    >



      <h2

        style={{

          color:"white",

          textAlign:"center",

          marginBottom:"20px",

          fontSize:"24px"

        }}

      >

        🧠 Root Cause Distribution

      </h2>






      <div

        style={{

          width:"350px",

          height:"350px",

          margin:"auto"

        }}


      >



        <Pie

          data={data}

          options={options}

        />



      </div>



    </div>


  );


}



export default RootCauseChart;