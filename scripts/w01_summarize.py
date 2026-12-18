#!/usr/bin/env python3

log = """
2026-12-07T10:00:00Z GET /api/builds?branch=main 200 120ms
2026-12-07T10:00:01Z GET /api/builds 503 900ms
2026-12-07T10:00:02Z POST /api/agents 201 45ms
garbage line
2026-12-07T10:00:03Z GET /health 200 abc
2026-12-07T10:00:04Z GET /api/agents 500 30ms
""".splitlines()

def summarize(lines, top=3):
    skipped = 0
    stats = {}
    for line in lines:
        print("* line: ", line)

        if len(line.split()) != 5:
            skipped += 1
            print("* Invalid line format, lina is skipped (", skipped, ")")
            continue

        (p_time, p_method, p_link, p_code, p_duration) = line.split()

        if len(p_code) != 3 or not (p_code.isdigit()):
            skipped += 1
            print("* Invalid code format, lina is skipped (", skipped, ")")
            continue

        if len(p_duration) < 3 or ((p_duration[-2:] != "ms") or not (p_duration[:-2].isdigit())):
            skipped += 1
            print("* Invalid code format, lina is skipped (", skipped, ")")
            continue

        base_path = p_link.split("?")[0]
        duration = int(p_duration[:-2])
        p_code = int(p_code)

        count_requests, count_5xx_responses, max_duration = stats.get(base_path, (0, 0, 0))
        stats[base_path] = (
            count_requests + 1,
            count_5xx_responses + (500 <= p_code < 600),
            max(max_duration, duration),
        )

    print("* Skipped: ", skipped)

    result = [
        (path, count, errors_5xx, max_ms)
        for path, (count, errors_5xx, max_ms) in stats.items()
    ]

    result.sort(key=lambda item: (-item[1], item[0]))

    return {
        "top": result[:max(0, top)],
        "skipped": skipped,
    }

summarize(log, top=2)
