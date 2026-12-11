# Rideau Canal Sensor Simulation

## Project Overview

This repository contains a Python-based IoT sensor simulator for the Rideau Canal Real-Time Monitoring System.

The simulator represents three sensor locations:

- Dow's Lake
- Fifth Avenue
- National Arts Centre (NAC)

It generates simulated environmental measurements and sends telemetry to Azure IoT Hub every 10 seconds.

## Sensor Measurements

Each sensor generates the following values:

| Measurement | Description | Unit |
|---|---|---|
| `iceThicknessCm` | Simulated ice thickness | cm |
| `surfaceTemperatureC` | Ice surface temperature | °C |
| `snowAccumulationCm` | Snow accumulation | cm |
| `externalTemperatureC` | External air temperature | °C |

Each JSON message also includes the sensor location and a UTC timestamp.

## Technologies

- Python
- Azure IoT Device SDK
- Azure IoT Hub
- python-dotenv
- JSON

## Repository Structure

```text
rideau-canal-sensor-simulation/
├── README.md
├── sensor_simulator.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR-REPOSITORY-URL
cd rideau-canal-sensor-simulation
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Add the three Azure IoT Hub device connection strings to `.env`.

Each connection string corresponds to one registered device:

- `DOWS_LAKE_CONNECTION_STRING`
- `FIFTH_AVENUE_CONNECTION_STRING`
- `NAC_CONNECTION_STRING`

Never commit the actual `.env` file or share its connection strings publicly.

### 5. Run the simulator

```bash
python sensor_simulator.py
```

The simulator connects to all three IoT Hub devices and begins sending JSON telemetry every 10 seconds.

Press `Ctrl + C` to stop the simulator.

## Example Telemetry Message

```json
{
  "location": "DowsLake",
  "timestamp": "2026-12-10T12:00:00+00:00",
  "iceThicknessCm": 32.5,
  "surfaceTemperatureC": -4.2,
  "snowAccumulationCm": 3.5,
  "externalTemperatureC": -12.0
}
```

Values are randomly generated for demonstration purposes.

## Related Repositories

See the main project repository for the complete Azure architecture, data processing pipeline, dashboard and documentation.
