from numpy import exp, log


def penrose_bound(n,p,k):
    """ Return the Penrose's tail-bound for binomial distribution: if k >= np, then P(X >= k) <= e(-np H(k/np))"""
    return exp(-n*p* H(k/(n*p)))


def H(x):
    return 1 - x + x * log(x)



def compute_max_overlap(intervals):
    """
    Computes the maximum overlap of a set of intervals.
    :param intervals: List of tuples representing intervals (start, end)
    :return: Maximum overlap
    """
    events = []
    for start, end in intervals:
        events.append((start, -1))  # Start of an interval
        events.append((end, 1))  # End of an interval

    events.sort()

    min_overlap = 0
    current_overlap = 0

    for _, event in events:
        current_overlap += event
        min_overlap = min(min_overlap, current_overlap)

    return -min_overlap