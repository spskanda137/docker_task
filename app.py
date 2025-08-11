from flask import Flask
from datetime import datetime
import os

app = Flask(__name__)

@app.route('/')
def hello():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"Hello from Docker! Current time: {now}"
    
    # Log to file
    with open("/app/logs/access.log", "a") as log_file:
        log_file.write(f"{now} - Accessed\n")
    
    return message

if __name__ == '__main__':
    port = int(os.environ.get("APP_PORT", 5000))
    app.run(host='0.0.0.0', port=port)

