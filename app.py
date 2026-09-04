from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Camera REC</title>
<style>
 body { font-family: sans-serif; text-align: center; background: #111; color: white; }
 #video { width: 95%; max-width: 500px; border-radius: 12px; margin-top: 10px; }
 #rec-dot { position: fixed; top: 10px; left: 10px; background: red; color: white; padding: 8px 12px; border-radius: 20px; font-weight: bold; display: none; z-index: 9999; }
 button { padding: 12px 18px; margin: 8px; border-radius: 8px; border: none; font-size: 16px; }
 .orange { background: orange; }
 .red { background: red; color: white; }
</style>
</head>
<body>
<div id="rec-dot">● REC en cours</div>
<h2>Camera Test</h2>
<video id="video" autoplay playsinline></video>
<br>
<button class="orange" onclick="fermerApercu()">Fermer l'aperçu (garder REC)</button>
<button class="red" onclick="stopCamera()">STOP</button>

<script>
let stream;
async function start() {
  stream = await navigator.mediaDevices.getUserMedia({video: true, audio: true});
  document.getElementById('video').srcObject = stream;
  document.getElementById('rec-dot').style.display = 'block';
}
function fermerApercu() {
  document.getElementById('video').style.display = 'none';
  alert('Aperçu fermé, mais REC reste visible en haut à gauche. La personne sait que ça filme.');
}
function stopCamera() {
  if(stream) stream.getTracks().forEach(t => t.stop());
  document.getElementById('rec-dot').style.display = 'none';
  alert('Camera arrêtée');
}
start();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return HTML

if __name__ == "__main__":
    # Important pour Render / GitHub Codespaces
    app.run(host="0.0.0.0", port=10000)
