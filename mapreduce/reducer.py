#!/usr/bin/env python3

import sys

current_threat = None
current_count = 0

for line in sys.stdin:

    threat, count = line.strip().split('\t')
    count = int(count)

    if current_threat == threat:
        current_count += count

    else:

        if current_threat:
            print(f"{current_threat}\t{current_count}")

        current_threat = threat
        current_count = count

if current_threat:
    print(f"{current_threat}\t{current_count}")
