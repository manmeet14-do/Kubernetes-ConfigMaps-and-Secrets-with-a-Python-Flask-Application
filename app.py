from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():

    app_name = os.getenv("APP_NAME", "Not Found")
    company = os.getenv("COMPANY", "Not Found")
    environment = os.getenv("ENVIRONMENT", "Not Found")
    version = os.getenv("VERSION", "Not Found")

    db_username = os.getenv("DB_USERNAME", "Not Found")
    db_password = os.getenv("DB_PASSWORD", "Not Found")

    return f"""
    <html>

        <head>
            <title>{app_name}</title>
        </head>

        <body style="font-family:Arial;text-align:center;margin-top:80px;">

            <h1>{app_name}</h1>

            <h2>Company : {company}</h2>

            <h3>Environment : {environment}</h3>

            <h3>Version : {version}</h3>

            <hr>

            <h3>Database Username : {db_username}</h3>

            <h3>Database Password : {db_password}</h3>

            <p>This application reads configuration from a Kubernetes ConfigMap and sensitive data from a Kubernetes Secret.</p>

        </body>

    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
