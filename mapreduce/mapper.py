#!/usr/bin/env python3

import sys
import csv

reader = csv.reader(sys.stdin)

# Skip header
next(reader)

for row in reader:

    threat = row[2]

    print(f"{threat}\t1")
