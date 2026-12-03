"""Synthetic reference implementation; not a frozen protocol or hardware validation."""
from dataclasses import dataclass
from numbers import Integral, Real
import numpy as np


def _int(v):
    return isinstance(v, Integral) and not isinstance(v, (bool, np.bool_))


def _finite(v):
    return isinstance(v, Real) and not isinstance(v, (bool, np.bool_)) and np.isfinite(v)


def fit_clock(app_s, eeg_s, *, max_residual_s=.01):
    """Affine EEG -> app clock. Reject anchors inconsistent with the affine model."""
    a, e = np.asarray(app_s, float), np.asarray(eeg_s, float)
    if (not _finite(max_residual_s) or max_residual_s <= 0 or a.ndim != 1
            or a.shape != e.shape or len(a) < 3 or not (np.isfinite(a).all() and np.isfinite(e).all())
            or np.any(np.diff(a) <= 0) or np.any(np.diff(e) <= 0)):
        raise ValueError('invalid anchors')
    # Center times to reduce loss of precision for large monotonic timestamps.
    ec, ac = e-e[0], a-a[0]
    slope, local_offset = np.polyfit(ec, ac, 1)
    offset = a[0]+local_offset-slope*e[0]
    residual = slope*ec+local_offset-ac
    if not np.isfinite([slope, offset]).all() or slope <= 0 or not np.isfinite(residual).all() or np.max(np.abs(residual)) > max_residual_s:
        raise ValueError('inconsistent clock anchors')
    return float(slope), float(offset)


def window_quality(sample_ids, eeg_uv, start, end, amplitude_uv=200., min_coverage=.95, min_span_uv=.1, *, max_repeat_fraction=.95):
    """Channel gate on a half-open grid; reject flatline and inadequate valid coverage."""
    ids, x = np.asarray(sample_ids), np.asarray(eeg_uv, float)
    if (not all(map(_int, (start,end))) or end-start < 2 or not _finite(amplitude_uv) or amplitude_uv <= 0
            or not _finite(min_coverage) or not 0 < min_coverage <= 1
            or not _finite(min_span_uv) or not 0 < min_span_uv < 2*amplitude_uv
            or not _finite(max_repeat_fraction) or not 0 < max_repeat_fraction < 1
            or ids.ndim != 1 or not np.issubdtype(ids.dtype, np.integer) or x.ndim != 2
            or x.shape[0] != len(ids) or x.shape[1] == 0 or len(np.unique(ids)) != len(ids)):
        raise ValueError('invalid sample grid or quality parameters')
    use = (ids >= start) & (ids < end)
    values = x[use]
    good = np.isfinite(values) & (np.abs(values) < amplitude_uv)
    result = np.zeros(x.shape[1], bool)
    for c in range(x.shape[1]):
        y = values[good[:,c],c]
        if len(y) >= 2 and len(y)/(end-start) >= min_coverage and np.ptp(y) >= min_span_uv:
            # Exact repeated values are a synthetic proxy for stuck ADC/contact.
            _, counts = np.unique(y, return_counts=True)
            result[c] = counts.max()/len(y) <= max_repeat_fraction
    return result


def log_band_power(sample_ids, eeg_uv, start, end, *, fs_hz, bands_hz,
                   artifact_free, power_floor, amplitude_uv=200., min_span_uv=.1, max_repeat_fraction=.95):
    """Hann periodogram with one-sided density; natural log of integrated band power.

    No interpolation. Complete consecutive samples and independent channel artifact
    flags are required. Flags are upstream inputs, not an EMG/motion classifier.
    Returns [channel, band] values and the qualified channel mask.
    """
    ids, x, flags = np.asarray(sample_ids), np.asarray(eeg_uv,float), np.asarray(artifact_free)
    if not _finite(fs_hz) or fs_hz <= 0 or not _finite(power_floor) or power_floor <= 0:
        raise ValueError('invalid spectral parameters')
    if x.ndim != 2 or flags.dtype != np.bool_ or flags.shape != (x.shape[1],):
        raise ValueError('artifact flags required per channel')
    q = window_quality(ids,x,start,end,amplitude_uv,1.,min_span_uv, max_repeat_fraction=max_repeat_fraction) & flags
    n = end-start
    if n < 4:
        raise ValueError('PSD needs at least four samples')
    f = np.fft.rfftfreq(n,1/fs_hz)
    masks = []
    for lo, hi in bands_hz:
        if not _finite(lo) or not _finite(hi) or not 0 <= lo < hi <= fs_hz/2:
            raise ValueError('invalid frequency band')
        mask = (f >= lo) & (f < hi)
        if not mask.any():
            raise ValueError('band contains no FFT bins')
        masks.append(mask)
    if not masks:
        raise ValueError('no bands')
    out = np.full((x.shape[1],len(masks)),np.nan)
    use = (ids >= start) & (ids < end)
    order = np.argsort(ids[use])
    if not np.array_equal(ids[use][order],np.arange(start,end)):
        return out,np.zeros_like(q)
    w = np.hanning(n)
    for c in np.flatnonzero(q):
        y = x[use][order,c]; y = y-y.mean()
        p = np.abs(np.fft.rfft(w*y))**2/(fs_hz*np.sum(w*w))
        p[1:-1 if n%2==0 else None] *= 2
        out[c] = [np.log(max(float(np.sum(p[m])*fs_hz/n),power_floor)) for m in masks]
    return out,q


def neural_distance(log_power, reference, valid, *, epsilon, min_features, feature_mask=None):
    """Single-window helper. For a sequence, use FrozenDistance to bind the mask."""
    x, ref, q = np.asarray(log_power,float), np.asarray(reference,float), np.asarray(valid)
    m = np.ones(x.shape,bool) if feature_mask is None else np.asarray(feature_mask)
    if (x.ndim != 1 or ref.ndim != 2 or ref.shape[1:] != x.shape or q.shape != x.shape
            or q.dtype != np.bool_ or m.shape != x.shape or m.dtype != np.bool_ or ref.shape[0] < 3
            or not _finite(epsilon) or epsilon <= 0 or not _int(min_features)
            or not 1 <= min_features <= len(x) or m.sum() < min_features):
        raise ValueError('invalid features/reference')
    if not (q[m].all() and np.isfinite(x[m]).all() and np.isfinite(ref[:,m]).all()):
        return np.nan
    med = np.median(ref[:,m],axis=0)
    mad = np.median(np.abs(ref[:,m]-med),axis=0)
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        result = np.median(np.abs(x[m]-med)/(1.4826*mad+epsilon))
    return float(result) if np.isfinite(result) else np.nan


@dataclass(frozen=True)
class Recovery:
    status: str
    onset_ms: int | None = None
    confirmation_ms: int | None = None
    censor_ms: int | None = None  # confirmation censoring
    onset_censor_ms: int | None = None  # last onset that could be confirmed


def recovery(ends_ms, distance, *, monitoring_ms, duration_ms, stride_ms,
             horizon_ms, threshold, consecutive, telemetry_complete=True,
             strict_horizon=False):
    """Conservative candidate rule; empty series is incomplete, not censored.

    strict_horizon=True excludes ends equal to the horizon (candidate P01 convention).
    Default False preserves the historical inclusive grid. Off-grid inputs are rejected.
    """
    t, d = np.asarray(ends_ms), np.asarray(distance,float)
    if (not all(map(_int,(monitoring_ms,duration_ms,stride_ms,horizon_ms,consecutive)))
            or not isinstance(strict_horizon,(bool,np.bool_))
            or not isinstance(telemetry_complete,(bool,np.bool_)) or t.ndim != 1 or t.shape != d.shape
            or (t.size > 0 and not np.issubdtype(t.dtype,np.integer)) or duration_ms <= 0 or stride_ms <= 0
            or stride_ms > duration_ms or horizon_ms < duration_ms or consecutive < 1 or not _finite(threshold) or threshold < 0
            or np.any(t[1:] <= t[:-1]) or np.any(d[np.isfinite(d)]<0)):
        raise ValueError('invalid recovery input')
    grid = range(int(monitoring_ms)+int(duration_ms),int(monitoring_ms)+int(horizon_ms)+(0 if strict_horizon else 1),int(stride_ms))
    if consecutive > len(grid) or any(int(v) not in grid for v in t):
        raise ValueError('off-grid window or impossible qualifying sequence')
    if not telemetry_complete:
        return Recovery('invalid_telemetry')
    by_end = dict(zip(t,d))
    run = 0
    invalid = False
    for end in grid:
        value = by_end.get(end,np.nan)
        if not np.isfinite(value):
            invalid,run = True,0
        elif value <= threshold:
            run += 1
            if run == consecutive:
                if invalid:
                    return Recovery('invalid_earlier_gap')
                return Recovery('observed',end-monitoring_ms-(consecutive-1)*stride_ms,end-monitoring_ms)
        else:
            run = 0
    if invalid:
        return Recovery('invalid_incomplete')
    return Recovery('right_censored',censor_ms=grid[-1]-monitoring_ms,onset_censor_ms=grid[-consecutive]-monitoring_ms)


@dataclass(frozen=True, init=False)
class FrozenDistance:
    """One immutable reference and feature configuration per analysis series.

    Call series() once for all windows of a given comparable sequence. A new
    model is a distinct calibration; outputs must not be pooled indiscriminately.
    """
    reference: tuple
    feature_mask: tuple
    epsilon: float
    min_features: int

    def __init__(self, reference, *, epsilon, min_features, feature_mask=None):
        ref = np.asarray(reference, float)
        if ref.ndim != 2 or ref.shape[1] == 0:
            raise ValueError('invalid calibration reference')
        mask = np.ones(ref.shape[1], bool) if feature_mask is None else np.asarray(feature_mask)
        # Reuse the single-window validator; require finite selected calibration.
        neural_distance(np.zeros(ref.shape[1]), ref, np.ones(ref.shape[1], bool),
                        epsilon=epsilon, min_features=min_features, feature_mask=mask)
        if not np.isfinite(ref[:, mask]).all():
            raise ValueError('nonfinite selected calibration features')
        object.__setattr__(self, 'reference', tuple(tuple(float(v) for v in row) for row in ref))
        object.__setattr__(self, 'feature_mask', tuple(bool(v) for v in mask))
        object.__setattr__(self, 'epsilon', float(epsilon))
        object.__setattr__(self, 'min_features', int(min_features))

    def series(self, log_power, valid):
        x, q = np.asarray(log_power, float), np.asarray(valid)
        if x.ndim != 2 or x.shape != q.shape or x.shape[1] != len(self.feature_mask) or q.dtype != np.bool_:
            raise ValueError('invalid window series')
        return np.asarray([neural_distance(row, self.reference, flags,
                           epsilon=self.epsilon, min_features=self.min_features,
                           feature_mask=self.feature_mask) for row, flags in zip(x, q)], float)

    def estimate_recovery(self, ends_ms, log_power, valid, **kwargs):
        return recovery(ends_ms, self.series(log_power, valid), **kwargs)


def validate_clock(slope, offset, app_reference_s, eeg_reference_s, *, max_error_s=.01):
    """Check a frozen clock fit against independently acquired paired markers.

    Independence is an experimental prerequisite, not something numbers prove.
    Returns max absolute error in seconds; rejects a fit beyond tolerance.
    """
    a, e = np.asarray(app_reference_s, float), np.asarray(eeg_reference_s, float)
    if (not all(map(_finite, (slope, offset, max_error_s))) or slope <= 0 or max_error_s <= 0
            or a.ndim != 1 or a.shape != e.shape or len(a) < 2
            or not (np.isfinite(a).all() and np.isfinite(e).all())
            or np.any(np.diff(a) <= 0) or np.any(np.diff(e) <= 0)):
        raise ValueError('invalid reference markers')
    error = float(np.max(np.abs(slope*e+offset-a)))
    if not np.isfinite(error) or error > max_error_s:
        raise ValueError('independent synchronization check failed')
    return error
