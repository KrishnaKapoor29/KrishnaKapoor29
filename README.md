# Krishna Kapoor
**Embedded Systems Engineer · Bengaluru, India**

I work on STM32 firmware, sensor interfaces and Python tools for testing connected devices. I’m open to **embedded firmware roles** and **freelance projects**.

[Portfolio](https://krishnakapoor29.github.io/) · [Résumé](https://krishnakapoor29.github.io/Krishna-Kapoor-Resume.pdf) · [Email me](mailto:krishna6342kapoor@gmail.com) · [Explore the telemetry lab](https://github.com/KrishnaKapoor29/firmware-telemetry-lab)

## [Embedded Projects · 30 STM32 labs](https://github.com/KrishnaKapoor29/embedded-projects)

Follow the series from [GPIO basics](https://github.com/KrishnaKapoor29/embedded-projects/tree/main/projects/01-led-blinking-system) to [FreeRTOS sensor monitoring](https://github.com/KrishnaKapoor29/embedded-projects/tree/main/projects/18-freertos-sensor-monitoring-system), [Modbus RTU](https://github.com/KrishnaKapoor29/embedded-projects/tree/main/projects/26-modbus-rtu-industrial-controller) and [industrial data acquisition and control](https://github.com/KrishnaKapoor29/embedded-projects/tree/main/projects/30-complete-industrial-control-and-data-acquisition-unit). Each project includes C source, host tests, wiring notes and a bench procedure. Physical validation is pending.

## Engineering portfolio

These five standalone projects use the NUCLEO-F446RE. Each includes a wiring diagram, build instructions and source code. The controller provides a common signal for the MQTT, Python and validation examples.

| Project | What to review |
|---|---|
| [ADC threshold controller](https://github.com/KrishnaKapoor29/stm32-adc-controller) | Bare-metal STM32F446 C/C++ controller with ADC hysteresis, LED output and serial telemetry |
| [Four-bus diagnostics](https://github.com/KrishnaKapoor29/stm32-bus-diagnostics) | STM32 UART echo, SPI loopback, I2C address probe and bxCAN silent loopback |
| [Serial to MQTT bridge](https://github.com/KrishnaKapoor29/mqtt-sensor-bridge) | STM32 serial telemetry to local MQTT with Python replay and Mosquitto integration tests |
| [Signal anomaly inspector](https://github.com/KrishnaKapoor29/python-signal-inspector) | Two-state k-means anomaly detection for STM32 ADC logs with automated JSON reports |
| [Embedded validation handbook](https://github.com/KrishnaKapoor29/embedded-validation-handbook) | Firmware requirements, interface specification, bench procedure and executable trace verification |

## Integrated example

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
