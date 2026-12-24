[![Krishna Kapoor — Embedded Systems Engineer in Bengaluru, India. Open to roles and freelance work. GitHub statistics, languages, weekly activity and 3D contributions.](dashboard.svg)](https://krishnakapoor29.github.io/)

<p align="center">
  <a href="https://krishnakapoor29.github.io/"><b>Portfolio</b></a>　 ·　 <a href="https://krishnakapoor29.github.io/Krishna-Kapoor-Resume.pdf"><b>Résumé</b></a>　 ·　 <a href="https://github.com/KrishnaKapoor29/embedded-projects"><b>30 STM32 labs</b></a>　 ·　 <a href="mailto:krishna6342kapoor@gmail.com"><b>Contact me</b></a>
</p>

[Dashboard refresh](https://github.com/KrishnaKapoor29/KrishnaKapoor29/actions/workflows/profile.yml) · Every 6 hours · Languages by bytes in public, non-fork repositories · Weekly bars and calendar heights use a logarithmic scale.

## Embedded firmware and connected devices

I build STM32 and ESP32 firmware, connect sensors to MQTT, and write Python tools that help engineers diagnose failures. Based in Bengaluru, I’m open to **embedded engineering roles and freelance projects**.

### [Featured project · From sensor to MQTT](https://github.com/KrishnaKapoor29/firmware-telemetry-lab)

A sensor suddenly reports **40°C**. Did the temperature change, or did a byte get corrupted in transit? Replay both cases without a board and follow the reading through the STM32 packet format, Python checks and MQTT gateway.

[Packet format](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/blob/main/docs/protocol.md)　·　[Gateway code](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/blob/main/gateway.py)　·　[Bench procedure](https://github.com/KrishnaKapoor29/firmware-telemetry-lab/blob/main/docs/bring-up.md)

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

The telemetry demo uses synthetic captures. The 30 labs include host tests and Cortex-M4 builds. Physical board validation is pending.

## Work with me

I’m available for sensor integration, firmware debugging, Python test automation and engineering documentation. For a project estimate, [send me](mailto:krishna6342kapoor@gmail.com) your board or MCU, the behavior you expect and any logs you can share.
