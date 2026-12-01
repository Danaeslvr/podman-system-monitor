from flask import Flask
import psutil
app = Flask(__name__)
@app.route("/")
def stats():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    net = psutil.net_io_counters()
    mb_sent = round(net.bytes_sent / (1024 * 1024), 2)
    mb_recv = round(net.bytes_recv / (1024 * 1024), 2)

    return f"""
    <html>
    <head>
         <meta https-equiv="refresh" content="3">
         <style>
             body {{ font-family: Arial, sans-serif; background: #1e1e1e; color: #f0f0f0; padding: 30px; }}
             .card {{ background: #2d2d2d; padding: 20px; border-radius: 8px; max-width: 400px; }}
             h1 {{ color: #ee0000; font-size: 22px; }}
         </style> 
    </head>
    <body>
        <div class="card">
             <h1>System & Network Monitor</h1>
             <p><b>CPU Usage:</b> {cpu}%</p>
             <p><b>RAM Usage:</b> {ram}%</p>
             <p><b>Disk Usage:</b> {disk}%</p>
             <p><b>Network Sent:</b> {mb_sent} MB</p>
             <p><b>Network Received:</b> {mb_recv} MB</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
