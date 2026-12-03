# Containerized system and network monitor

A lightweight web dashboard built with python ( Flask and psutil ) and containerized using podman. It monitors real-time CPU , RAM, Disk and Network I/O metrics inside an isolated Linux container.

## Tech stack
* **Python 3.11** (Flask, psutil)
* **Podman** (Rootless container engine)
## Live Demo (Red Hat Openshift)
Deployed on Red Hat Openshift Developer Sandbox: https://podman-system-monitor-git-danaeslvr-dev.apps.rm2.thpm.p1.openshiftapps.com/
## How to run
1. **Clone the repository and enter the folder:**
   git clone https://github.com && cd podman-system-monitor

2. **Build the container image:**
podman build -t my-sys-monitor .

3. **Run the container:**
podman run -d -p 5000:5000 --name monitor-app my-sys-monitor

4. **Open in browser:**
Navigate to 'http://localhost:5000'

