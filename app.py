from flask import Flask

app = Flask(__name__)

@app.route("/")
def accueil():
    return """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
         <meta charset="UTF-8">
         <meta name="viewport" content="width=device-width, initial-scale=1">

         <title>TAXI FINDER</title>

         <link rel="stylesheet"

href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">

	 <style>
	     * {
    		box-sizing: border-box;
	 }
	 body {
    	     font-family: Arial, sans-serif;
    	     text-align: center;
    	     margin: 0;
    	     padding: 20px 12px;
    	     background: #f1f5f9;
    	     color: #172554;
	 }
	 h1 {
    	     font-size: 36px;
   	     color: #075985;
	 }

	 h3 {
    	     font-size: 23px;
	 }

	 p {
    	     font-size: 17px;
    	     color: #475569;
	     }

	 #carte {
   	     height: 450px;
    	     width: 100%;
   	     max-width: 900px;
   	     margin: 25px auto;
   	     border: 3px solid white;
   	     border-radius: 18px;
    	     box-shadow: 0 5px 18px rgba(0,0,0,0.15);
    	     overflow: hidden;
	 }
     </style>
   </head>

   <body>

       <h1>🚕 TAXI FINDER</h1>
       <h3>Bienvenue à Ouagadougou !</h3>

       <p>Retrouvez les taxis près de vous</p>
       <button onclick="maPosition()">
           📍MA POSITION
       </button>
       <br><br>

       <button onclick="alert('Mode chauffeur bientôt disponible !')">
              🚕 JE SUIS CHAUFFEUR
       </button>

       <div id="carte"></div>

       <script
src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

       <script>
function maPosition() {
    if (navigator.geolocation) {

navigator.geolocation.getCurrentPosition(
            function(position) {
                const latitude = position.coords.latitude;
                const longitude = position.coords.longitude;

carte.setView([latitude, longitude], 16);

               L.marker([latitude, longitude])
                   .addTo(carte)
		   .bindPopup("Vous êtes ici !")
		   .openPopup();
	   },
	   function() {
	       alert("Impossible de récupérez votre position.")
           }
        );
    } else {
        alert("GPS non disponiblesur ce navigateur.");
    }
}
           const carte = L.map('carte').setView([12.3714, -1.5197], 13
          );

          L.tileLayer(

'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png' ,
              {
		 attribution:
'&copy; OpenStreetMap'
              }
          ).addTo(carte);

          L.marker([12.3714, -1.5197])

              .addTo(carte)
	      .bindPopup('Bienvenue à Ouagadougou !')
	      .openPopup();
       </script>

   </body>
   </html>
   """

if __name__== "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
