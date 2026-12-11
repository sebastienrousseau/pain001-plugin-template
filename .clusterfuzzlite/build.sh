#!/bin/bash -eu
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
cd "$SRC/pain001-plugin-template"
awk '/^atheris==/{skip=1; next} skip && /^[^ ]/{skip=0} !skip' \
  requirements/fuzz.txt > /tmp/cfl-reqs.txt
pip3 install --require-hashes -r /tmp/cfl-reqs.txt
for fuzzer in fuzz/fuzz_*.py; do
  name="$(basename "$fuzzer" .py)"
  compile_python_fuzzer "$fuzzer" \
    --hidden-import pain001.plugins \
    --collect-data pain001 \
    --add-data "{{cookiecutter.project_name}}:{{cookiecutter.project_name}}"
  if [ -d fuzz/corpus ]; then
    zip -jq "$OUT/${name}_seed_corpus.zip" fuzz/corpus/*
  fi
done
