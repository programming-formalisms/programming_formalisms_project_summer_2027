#!/bin/bash
#
# Run the script
#
# Usage:
#
#   ./scripts/run_script.sh
#
#
#
if [[ "$PWD" =~ scripts$ ]]; then
    echo "Please run the script from the project root. "
    echo "Present working director: $PWD"
    echo " "
    echo "Tip: like this"
    echo " "
    echo "./scripts/run_script.sh"
    exit 42
fi

# Run the code
python3 src/main.py
