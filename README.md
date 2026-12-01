# Containerized system and network monitor

A lightweight web dashboard built with python ( Flask and psutil ) and containerized using podman. It monitors real-time CPU , RAM, Disk and Network I/O metrcis inside and isolated Linux container.

## Tech stack
* **Python 3.11** (Flask, psutil)
* **Podman** (Rootless container engine)

## How to run

1. **Build the container image:**
   ```bash
   podman build -t my-sys-monitor .
```
2. Run the container:
   podman run -d -p 5000:5000 --name monitor-app my-sys-monitor

3. Open in browser: 
   Go to http://localhost:5000
