from flask import Flask, jsonify
from curl_cffi import requests as cr

app = Flask(__name__)

@app.route("/track/<barcode>")
def track(barcode):
    url = f"https://egyptpost.gov.eg/ar-EG/TrackTrace/GetShipmentDetails?barcode={barcode}"
    try:
        r = cr.get(url, impersonate="chrome120", timeout=15)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
```

اضغط **Commit new file**

---

**3. اعمل ملف تاني اسمه `requirements.txt`**
```
flask
curl_cffi
