#!/bin/sh
set -eu
cd "$(dirname "$0")"
${LEAN:-lean} --version
${LEAN:-lean} Split.lean
