# SMRT Operations Centre Simulation

An interactive, dual-screen IT operations simulation developed for Republic Polytechnic's Open House.

The application challenges participants to act as IT operations engineers, diagnose an MRT fare gate outage and restore services through infrastructure troubleshooting and incident management.

## Key Features

- Interactive command-line troubleshooting
- Live infrastructure monitoring dashboard
- Simulated data centre failover
- Server auto-scaling simulation
- Incident ticket management
- Real-time synchronisation between workstation and dashboard
- Multiple independent booth sessions
- Offline operation without external dependencies

## Technical Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python 3 |
| Communication | HTTP API, JSON |
| Networking | Local Area Network (LAN) |
| Server | Python ThreadingHTTPServer |

## System Architecture

The application consists of three main components:

- **Engineer Workstation:** Interactive troubleshooting and incident resolution interface.
- **Python Server:** Manages application state and synchronises connected screens through HTTP APIs.
- **Operations Dashboard:** Displays infrastructure status and incident updates.

## Getting Started

### Requirements

- Python 3
- Modern web browser
- Second display or computer (optional)

### Run the Application

Clone the repository:

    git clone https://github.com/YeSwanKyaw/smrt-ops-booth.git
    cd smrt-ops-booth

Start the server:

    python server.py

Open the workstation:

    http://localhost:8000

Open the operations dashboard:

    http://localhost:8000/#wall

For a separate dashboard computer, connect both devices to the same local network and use the server's local IP address.

Windows and macOS startup scripts are also provided.

## Project Status

Currently in development for Republic Polytechnic's Open House.

## Learning Outcomes

- IT incident management
- Infrastructure monitoring
- Disaster recovery and service continuity
- Cloud computing and auto-scaling concepts
- Client-server architecture
- Network communication

## Disclaimer

This is an educational simulation, not an actual SMRT production system. It is designed for trusted local network use, not public internet deployment.
