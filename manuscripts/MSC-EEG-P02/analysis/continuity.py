"""Host-side continuity diagnostics; no inference of physical packet loss."""
import math


def summarize_continuity(events, *, gap_threshold_s=0.2):
    """Events are (connection_epoch, monotonic_seconds, frame_index).

    Frame indices must be unwrapped upstream within each connection epoch.
    Epoch changes identify observed reconnects, not their cause.
    """
    if not math.isfinite(gap_threshold_s) or gap_threshold_s <= 0:
        raise ValueError("Invalid gap threshold")
    gaps = jumps = duplicates = reconnects = reversals = 0
    longest = 0.0
    previous = None
    for epoch, timestamp, index in events:
        if not math.isfinite(timestamp) or type(index) is not int or index < 0:
            raise ValueError("Invalid event")
        if previous is not None:
            old_epoch, old_time, old_index = previous
            delta = timestamp - old_time
            if delta < 0:
                raise ValueError("Nonmonotonic host clock")
            if epoch != old_epoch:
                reconnects += 1
            else:
                longest = max(longest, delta)
                gaps += delta > gap_threshold_s
                step = index - old_index
                jumps += max(0, step - 1)
                duplicates += step == 0
                reversals += step < 0
        previous = epoch, timestamp, index
    return {
        "host_gaps": gaps,
        "longest_within_connection_gap_s": longest if previous is not None else None,
        "counter_skipped_indices": jumps,
        "duplicate_indices": duplicates,
        "counter_reversals": reversals,
        "observed_reconnects": reconnects,
        "physical_packet_loss": None,
    }
