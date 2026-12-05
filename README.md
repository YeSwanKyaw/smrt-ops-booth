# SMRT Operations Centre Simulation

An interactive IT operations simulation developed for Republic Polytechnic Open House. Visitors take on the role of an IT engineer, investigating and resolving a simulated MRT fare gate outage using network troubleshooting, data centre failover and server scaling.

## Screenshots

### Critical outage
![Critical outage](screenshots/Dashboard.png)

### Service recovery
![Service recovery](screenshots/Recovery.png)

### Stabilised operations
![Stabilised operations](screenshots/Settled.png)

## Key Features

- Live operations dashboard with simulated train movements and commuter congestion.
- Incident management with a guided 12-objective runbook.
- Interactive terminal for network troubleshooting and log analysis.
- Data centre failover and server scaling simulation.
- Infrastructure monitoring and service recovery verification.
- Synchronised engineer workstation and live display.

## Technology Stack

HTML, CSS, JavaScript and Python.

## How to Run

1. Clone or download this repository.
2. Install Python 3.
3. Open a terminal in the project folder and run:

   ```bash
   python server.py
   ```

   On Windows, use `py server.py` if `python` is not recognised.

4. Open the following pages in your browser:
   - [Engineer workstation](http://localhost:8000/#workstation)
   - [Live operations dashboard](http://localhost:8000/#wall)

## Additional Screenshots

- [Incident management](screenshots/Incident%20pic.png)
- [Monitoring](screenshots/Monitoring%20pic.png)
- [Terminal](screenshots/Terminal%20pic.png)
- [Data centres](screenshots/Datacenters%20pic.png)
- [Auto scaling](screenshots/Autoscaling%20pic.png)

## Disclaimer

This is an educational simulation, not an official SMRT application. All incidents, infrastructure and operational metrics are simulated.
