#!/bin/bash
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for f in moments witness; do
    python3 "$f.py" > "$work/$f.log"
    diff -u "$f.log" "$work/$f.log"
    echo "$f passed"
done
for f in dual affine; do
    g++ -std=c++17 -O3 -march=native "$f.cpp" -o "$work/$f"
    "$work/$f" > "$work/$f.log"
    diff -u "$f.log" "$work/$f.log"
    echo "$f passed"
done
