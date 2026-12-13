"""T02 prospective scoring; no empirical data or reliability claims."""


def _check(values, allowed):
    if any(v is not None and (type(v) is not int or v not in allowed)
           for v in values):
        raise ValueError("invalid rating")


def prompt_score(codes):
    """One code per frozen applicable premise; None means NA, not zero."""
    codes = tuple(codes)
    _check(codes, (0, 1))
    k = len(codes)
    if not k or None in codes:
        return k, None, None, None
    a = sum(codes)
    return k, a, k - a, a / k


def quality_score(ratings):
    """Four dimensions, each 0–2; no partial sums."""
    ratings = tuple(ratings)
    if len(ratings) != 4:
        raise ValueError("four dimensions required")
    _check(ratings, (0, 1, 2))
    return None if None in ratings else sum(ratings)


def _pairs(rows, allowed):
    pairs = [tuple(row) for row in rows]
    if any(len(row) != 2 for row in pairs):
        raise ValueError("two ratings required")
    for row in pairs:
        _check(row, allowed)
    complete = [row for row in pairs if None not in row]
    return complete, len(pairs) - len(complete)


def kappa(rows, *, ordinal=False):
    """Binary Cohen kappa or linear weighted kappa for scores 0–2."""
    m = 3 if ordinal else 2
    pairs, missing = _pairs(rows, range(m))
    n = len(pairs)
    table = [[0] * m for _ in range(m)]
    for a, b in pairs:
        table[a][b] += 1
    left = [sum(row) for row in table]
    right = [sum(row[j] for row in table) for j in range(m)]
    # Linear disagreement weights; the common scale cancels in kappa.
    observed = sum(abs(i-j)*table[i][j] for i in range(m) for j in range(m))
    expected = sum(abs(i-j)*left[i]*right[j] for i in range(m) for j in range(m))
    value = 1 - n*observed/expected if expected else None
    agreement = sum(table[i][i] for i in range(m))/n if n else None
    return {"value": value, "n": n, "missing": missing, "table": table,
            "agreement": agreement}


def icc_a1(rows):
    """Two-way absolute agreement, single rating; complete paired Q only."""
    pairs, missing = _pairs(rows, range(9))
    n = len(pairs)
    value = None
    if n >= 2:
        grand = sum(sum(row) for row in pairs)/(2*n)
        means = [sum(row)/2 for row in pairs]
        cols = [sum(row[j] for row in pairs)/n for j in range(2)]
        msr = 2*sum((x-grand)**2 for x in means)/(n-1)
        msc = n*sum((x-grand)**2 for x in cols)
        mse = sum((row[j]-means[i]-cols[j]+grand)**2
                  for i, row in enumerate(pairs) for j in range(2))/(n-1)
        denominator = msr + mse + 2*(msc-mse)/n
        if denominator > 0:
            value = (msr-mse)/denominator
    return {"value": value, "n": n, "missing": missing}
