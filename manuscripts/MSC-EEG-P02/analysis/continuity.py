"""Host-side continuity diagnostics; no inference of physical packet loss."""
import math


def summarize_continuity(events, *, gap_threshold_s=0.2):
    """Events are (connection_epoch, monotonic_seconds, frame_index).

    Frame indices must be unwrapped upstream within each connection epoch.
    Epoch changes identify observed reconnects, not their cause; an epoch
    identifier must not recur after a different epoch. Within-connection gap
    maximum is None if no within-connection interval was observed. The legacy
    counter_skipped_indices key counts positive forward-step excess, not
    unique missing indices or physical packet loss. Late arrivals and
    reversals are not reconciled by this diagnostic.
    """
    if not math.isfinite(gap_threshold_s) or gap_threshold_s <= 0:
        raise ValueError("Invalid gap threshold")
    gaps = jumps = duplicates = reconnects = reversals = 0
    longest = None
    previous = None
    seen_epochs = []
    for epoch, timestamp, index in events:
        if not math.isfinite(timestamp) or type(index) is not int or index < 0:
            raise ValueError("Invalid event")
        if previous is None:
            seen_epochs.append(epoch)
        else:
            old_epoch, old_time, old_index = previous
            delta = timestamp - old_time
            if delta < 0:
                raise ValueError("Nonmonotonic host clock")
            if epoch != old_epoch:
                if epoch in seen_epochs:
                    raise ValueError("Reused connection epoch")
                seen_epochs.append(epoch)
                reconnects += 1
            else:
                longest = delta if longest is None else max(longest, delta)
                gaps += delta > gap_threshold_s
                step = index - old_index
                jumps += max(0, step - 1)
                duplicates += step == 0
                reversals += step < 0
        previous = epoch, timestamp, index
    return {
        "host_gaps": gaps,
        "longest_within_connection_gap_s": longest,
        "counter_skipped_indices": jumps,
        "duplicate_indices": duplicates,
        "counter_reversals": reversals,
        "observed_reconnects": reconnects,
        "physical_packet_loss": None,
    }
