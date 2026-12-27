# IoT Engineering Playbook

1. **Define:** monitored variable, environment, range, accuracy, sample interval, response time, and failure consequences. Separate prototype from certified use.
2. **Verify hardware:** record exact part, datasheet, voltage, logic level, current, pinout, interface, tolerances, and environmental limits. Calculate power budget and verify grounding/battery protection.
3. **Design firmware:** document wiring first; define sampling, filtering, calibration, debounce, hysteresis, states, watchdog, and sensor-disconnect detection.
4. **Define telemetry:** specify schema, units, timestamp, device ID, sequence, status flags, protocol, reconnect, buffering, and offline behavior.
5. **Test:** use known references; test range limits, noise, ambient variation, power/network loss, restart, and sensor failure. Record expected vs actual results.
6. **Operate:** document firmware versions, provisioning, monitoring, maintenance, and rollback. Keep credentials out of source and logs.

**Safety:** a working prototype is not proof of clinical or industrial validation; state uncertainty and limitations.