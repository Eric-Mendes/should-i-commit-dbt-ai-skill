#!/bin/bash

# To add a new skill, add a new case statement below.
# The name of the skill should be the name of the file in the skills directory.
# The description should be a short summary of what the skill does.

case "$1" in
  "should-i-commit")
    echo "Checks if the changed files are part of a continuous branch of the data lineage."
    ;;
  *)
    echo "Unknown skill: $1"
    ;;
esac
