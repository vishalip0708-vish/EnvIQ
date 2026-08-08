import "./RootCause.css";

function RootCause({ rootCause }) {

  if (!rootCause || Object.keys(rootCause).length === 0) {
    return null;
  }


  return (

    <section className="rootcause-section">

      <div className="rootcause-container">


        <h1>🧠 Root Cause Analysis</h1>


        <p className="subtitle">
          AI-powered explanation of the major contributors to urban heat.
        </p>



        <div className="rootcause-grid">


          <div className="card">

            <h2>🔥 Primary Cause</h2>

            <p>
              {rootCause["Primary Cause"]}
            </p>

          </div>




          <div className="card">

            <h2>📊 Confidence</h2>

            <p>
              {rootCause.Confidence}%
            </p>

          </div>


        </div>





        <div className="card full-width">


          <h2>⚠ Secondary Causes</h2>


          <ul>

            {rootCause["Secondary Causes"]?.map((cause, index) => (

              <li key={index}>
                {cause}
              </li>

            ))}


          </ul>


        </div>






        <div className="card full-width">


          <h2>📖 AI Explanation</h2>


          <ul>


            {Array.isArray(rootCause.Explanation) ? (

              rootCause.Explanation.map((item, index) => (

                <li key={index}>
                  {item}
                </li>

              ))

            ) : (

              <li>
                {rootCause.Explanation}
              </li>

            )}


          </ul>


        </div>





      </div>


    </section>

  );

}


export default RootCause;