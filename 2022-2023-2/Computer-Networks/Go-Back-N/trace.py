"""Go-Back-N in memory / 在内存中演示回退 N 帧协议。"""

from packet import extract, make


def transfer(frames, window, drop_once):
    """Drop one frame on the first attempt. Deliver only in-order payloads."""
    if window < 1 or not 0 <= drop_once < len(frames):
        raise ValueError("Check the window size and the missing frame number.")
    expected = 0
    delivered = []
    trace = []
    while expected < len(frames):
        base = expected
        stop = min(base + window, len(frames))
        for sequence in range(base, stop):
            if sequence == drop_once:
                drop_once = None
                trace.append((sequence, "lost", expected))
                continue
            # Zero is a placeholder. This exercise isolates the sequence logic.
            number, _, payload = extract(make(sequence, 0, frames[sequence]))
            if number == expected:
                delivered.append(payload)
                expected += 1
                result = "accepted"
            else:
                result = "discarded"
            trace.append((number, result, expected))
        if expected < stop:
            # Model the timeout. Retransmit from the first missing frame.
            trace.append((expected, "timeout", expected))
    return delivered, trace


if __name__ == "__main__":
    data = [b"A", b"B", b"C", b"D", b"E"]
    output, events = transfer(data, window=3, drop_once=1)
    for sequence, result, expected in events:
        print(f"{sequence} {result:9} next={expected}")
    assert output == data
    print(b"".join(output).decode("ascii"))
