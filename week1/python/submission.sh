#!/usr/bin/env bash
read -rp "Roll number: " roll

mkdir "$roll"
cp ./q*.py "$roll"/
tar -cf "$roll.tar" "$roll"
rm -r "$roll"

echo "Created $roll.tar - submit this file."