#!/usr/bin/env bash
set -euo pipefail
umask 077
OUT=${1:-masgel-release.p12}
[[ ! -e "$OUT" ]] || { echo 'Will not overwrite existing keystore'; exit 1; }
keytool -genkeypair -keystore "$OUT" -storetype PKCS12 -alias masgel -keyalg RSA -keysize 4096 -validity 10000 -dname 'CN=MasGel Project,O=MasGel Project'
keytool -list -v -keystore "$OUT" -alias masgel
