"""Offline synthetic stereo reference. No playback or device access."""
import json
from pathlib import Path
import numpy as np

def generate(c, start=0):
    if c.get("purpose") != "SYNTHETIC_OFFLINE_ONLY" or c.get("participant_ready") is not False:
        raise ValueError("offline fixtures only")
    fs, n = c["sample_rate_hz"], c["pulse_count"]
    if type(fs) is not int or fs <= 0 or type(n) is not int or n <= 0 or n % 2:
        raise ValueError("invalid sample rate or pulse count")
    if start not in (0, 1):
        raise ValueError("invalid starting channel")
    dur = fs * c["pulse_ms"] / 1000
    period = fs * c["period_ms"] / 1000
    freq, amp = c["tone_hz"], c["amplitude_fs"]
    if not (np.isfinite([dur, period, freq, amp]).all() and
            dur.is_integer() and period.is_integer() and 2 <= dur <= period and
            0 < freq < fs / 2 and 0 < amp < 1):
        raise ValueError("invalid digital fixture parameters")
    dur, period = int(dur), int(period)
    t = np.arange(dur) / fs
    pulse = amp * np.sin(2*np.pi*freq*t) * np.hanning(dur)
    a = np.zeros((n*period, 2))
    b, quiet = a.copy(), a.copy()
    markers = []
    for j in range(n):
        i = j * period
        channel = (start+j) % 2
        a[i:i+dur, channel] = pulse
        b[i:i+dur, :] = pulse[:, None] / np.sqrt(2)
        markers.append({"pulse": j, "onset_sample": i, "offset_sample": i+dur,
                        "a_channel": channel, "planned_time_s": i/fs})
    return {"A": a, "B": b, "C": quiet}, markers

def main():
    c = json.loads(Path(__file__).with_name("t03_audio_fixture.json").read_text())
    signals, markers = generate(c)
    report = {"scope": "DIGITAL_ONLY", "physical_qualification": "NOT_VERIFIED",
              "participant_ready": False, "markers": markers,
              "energy_by_channel": {k: (v*v).sum(axis=0).tolist() for k,v in signals.items()},
              "peak_by_channel": {k: np.abs(v).max(axis=0).tolist() for k,v in signals.items()}}
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
