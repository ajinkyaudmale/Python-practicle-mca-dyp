import datetime
import functools
import statistics


# 1. DECORATOR FOR AUDIT LOGGING
def audit_logger(func):
    @functools.wraps(func)  # keeps __name__ and __doc__
    def wrapper(*args, **kwargs):
        print(f"[AUDIT] Running {func.__name__} at {datetime.datetime.now()}")
        result = func(*args, **kwargs)
        return result  # pass the value back to the caller
    return wrapper


# 2. OOP & DATA STRUCTURES
class EnergySensor:
    def __init__(self, block_name, threshold_kwh):
        self.block_name = block_name
        self.threshold_kwh = threshold_kwh
        self.all_readings = []  # separate list for every object

    def ingest_data(self, raw_data):
        """
        raw_data is a list of tuples: (hour_int, kwh_float)
        Valid hours are 0 to 23. Negative kwh values are sensor glitches.
        """
        for hour, kwh in raw_data:
            if not 0 <= hour <= 23 or kwh < 0:
                continue  # skip only the bad reading
            self.all_readings.append((hour, kwh))


# 3. GENERATOR FOR MEMORY-EFFICIENT STREAMING
def spike_stream(readings, threshold):
    """Yield (hour, kwh) tuples where kwh exceeds threshold."""
    for hour, kwh in readings:
        if kwh > threshold:
            yield hour, kwh


# 4. OPEN-ENDED EXTENSION & EXECUTION
class CampusAuditReport(EnergySensor):
    def __init__(self, block_name, threshold_kwh, tariff_rate=8.5):
        super().__init__(block_name, threshold_kwh)
        self.tariff_rate = tariff_rate

    @audit_logger
    def generate_summary(self):
        """Return consumption, cost, spike and mean statistics."""
        values = [kwh for _, kwh in self.all_readings]
        total_kwh = sum(values)

        spike_count = 0
        peak_spike = 0.0
        for _, kwh in spike_stream(self.all_readings, self.threshold_kwh):
            spike_count += 1
            peak_spike = max(peak_spike, kwh)

        return {
            "block_name": self.block_name,
            "total_kwh": round(total_kwh, 2),
            "total_cost": round(total_kwh * self.tariff_rate, 2),
            "spike_count": spike_count,
            "peak_kwh": peak_spike,
            "mean_kwh": round(statistics.mean(values), 3) if values else 0.0,
        }


# --- TEST HARNESS (Do not modify test inputs) ---
if __name__ == "__main__":
    cs_block = CampusAuditReport("Computer Science Block", threshold_kwh=50.0, tariff_rate=9.0)
    admin_block = CampusAuditReport("Admin Block", threshold_kwh=30.0)

    cs_data = [(0, 42.5), (1, -15.0), (2, 55.0), (25, 60.0), (3, 50.0), (4, 72.0)]
    admin_data = [(0, 20.0), (1, 35.0)]

    cs_block.ingest_data(cs_data)
    admin_block.ingest_data(admin_data)

    # Verify isolation between instances
    assert len(cs_block.all_readings) == 4, f"Expected 4 readings, got {len(cs_block.all_readings)}"
    assert len(admin_block.all_readings) == 2, f"Expected 2 readings, got {len(admin_block.all_readings)}"

    # Verify generator behavior
    stream = spike_stream(cs_block.all_readings, cs_block.threshold_kwh)
    assert hasattr(stream, '__next__'), "spike_stream must be a generator!"
    assert list(stream) == [(2, 55.0), (4, 72.0)], "Incorrect spike filtering!"

    # Verify decorator metadata preservation & summary output
    assert cs_block.generate_summary.__name__ == "generate_summary", "Decorator broke function metadata!"
    report = cs_block.generate_summary()
    assert isinstance(report, dict) and report.get("total_kwh") == 219.5, "Summary calculation failed!"
    print("All assertions passed! Report:", report)
