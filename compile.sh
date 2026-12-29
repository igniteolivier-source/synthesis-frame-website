#!/usr/bin/env bash
# Build the project: regenerate the Elm function cheat sheet, run tests, compile.
# Keep in step with compile.js and compile.ps1.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

echo "Building preserved website and checking its assets..."
python3 scripts/node/build-website.py
python3 scripts/node/test-website.py

echo "Generating Elm function documentation..."
node LLMBuildTools/gen-elm-functions.cjs --exclude src/Evergreen

echo "Running tests..."
elm-test-rs --compiler lam

echo "Compiling Lamdera..."
lam make src/Backend.elm src/Frontend.elm src/RPC.elm --output=/dev/null

echo "Build completed successfully!"
