from codecarbon import EmissionsTracker
import time


def measure_time_and_energy(func, *args, **kwargs):
    tracker = EmissionsTracker(
        measure_power_secs=1,
        log_level="error"
    )

    tracker.start()

    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    end_time = time.perf_counter()

    emissions = tracker.stop()

    elapsed = end_time - start_time

    if emissions is None:
        emissions = 0.0

    # Yaklaşık dönüşüm: kgCO2e -> kWh -> Joule
    energy_kwh = emissions / 0.4
    energy_joule = energy_kwh * 3_600_000

    return elapsed, energy_joule, result