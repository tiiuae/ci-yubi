#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2022-2024 TII (SSRC) and the Ghaf contributors            # SPDX-License-Identifier: Apache-2.0
# shellcheck shell=bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CREATE_TEST_CA="$SCRIPT_DIR/create-test-ca.sh"

"$CREATE_TEST_CA" --create-root

CREATE_ALL=(--create-intermediate --create-slsa --create-cosign --create-ota --create-uefi)

for env in dev prod dbg; do
  "$CREATE_TEST_CA" "${CREATE_ALL[@]}" --env "$env"
done
"$CREATE_TEST_CA" "${CREATE_ALL[@]}" --create-release-policy --env release
