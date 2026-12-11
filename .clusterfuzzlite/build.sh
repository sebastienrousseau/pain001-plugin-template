#!/bin/bash -eu
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
cd "$SRC/pain001-plugin-template"
pip3 install --require-hashes -r requirements/fuzz.txt
for fuzzer in fuzz/fuzz_*.py; do
  name="$(basename "$fuzzer" .py)"
  compile_python_fuzzer "$fuzzer"
  if [ -d fuzz/corpus ]; then
    zip -jq "$OUT/${name}_seed_corpus.zip" fuzz/corpus/*
  fi
done
