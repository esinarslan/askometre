from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>Askometre</title>

        <style>
            body {
                background: pink;
                text-align: center;
                font-family: Arial;
                padding-top: 50px;
            }

            h1 {
                font-size: 40px;
            }

            input {
                padding: 10px;
                margin: 8px;
                width: 220px;
                border-radius: 8px;
                border: 1px solid gray;
            }

            button {
                padding: 12px 25px;
                font-size: 18px;
                border-radius: 10px;
                border: none;
                background-color: hotpink;
                color: white;
                cursor: pointer;
            }

            #sonuc {
                font-size: 30px;
                margin-top: 25px;
                font-weight: bold;
            }
        </style>
    </head>

    <body>
        <h1>♡ ASKOMETRE ♡</h1>

        <p>Iki kisinin adini yaz:</p>

        <input type="text" id="isim1" placeholder="Birinci kisinin adi">
        <br>

        <input type="text" id="isim2" placeholder="Ikinci kisinin adi">
        <br><br>

        <button onclick="hesapla()">HESAPLA</button>

        <div id="sonuc"></div>

        <script>
            function hesapla() {
                let isim1 = document.getElementById("isim1").value;
                let isim2 = document.getElementById("isim2").value;

                if (isim1 == "" || isim2 == "") {
                    document.getElementById("sonuc").innerHTML =
                        "Lutfen iki ismi de yaz!";
                    return;
                }

                let yuzde = Math.floor(Math.random() * 101);

                document.getElementById("sonuc").innerHTML =
                    isim1 + " ve " + isim2 + " ask uyumu: %" + yuzde + " ♡";
            }
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)