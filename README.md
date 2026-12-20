# Krishna Kapoor
**Embedded Systems Engineer · Bengaluru, India**

I work on STM32 firmware, sensor interfaces and Python tools for testing connected devices. I’m open to **embedded firmware roles** and **freelance projects**.

[Email me](mailto:krishna6342kapoor@gmail.com) · [Explore the telemetry lab](https://github.com/KrishnaKapoor29/firmware-telemetry-lab)

## Featured work

### [From sensor to MQTT](https://github.com/KrishnaKapoor29/firmware-telemetry-lab)

A sensor reports 40°C. Is the packet corrupt, or has the temperature changed? This demo follows a reading from an STM32 through packet validation and a Python anomaly detector. You can replay the failure cases without a board.

| Area | Code and design notes |
|---|---|
| Embedded C / C++ | [STM32 HAL examples](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/tree/main/firmware) · signed sensor data and a fixed-memory filter |
| UART · SPI · I2C · CAN | [Bench procedure](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/blob/main/docs/bring-up.md) · loopback, framing and fault isolation |
| IoT and Python automation | [MQTT replay and k-NN anomaly detection](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/blob/main/gateway.py) |
| Technical writing | [Interface specification](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/blob/main/docs/protocol.md) · byte layout, worked example and message delivery |

The lab uses synthetic captures and host tests. Hardware validation is still pending.

## Work with me

I’m available for sensor integration, firmware debugging, Python test automation and engineering documentation. For a project estimate, [send me](mailto:krishna6342kapoor@gmail.com) your board or MCU, the behavior you expect and any logs you can share.
