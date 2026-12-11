# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Standard Unix installation contract honoring PREFIX and DESTDIR.

include Makefile

PREFIX ?= /usr/local
DESTDIR ?=
SHAREDIR := $(DESTDIR)$(PREFIX)/share/pain001-plugin-template
DOCDIR := $(DESTDIR)$(PREFIX)/share/doc/pain001-plugin-template

.PHONY: install uninstall

install:
	install -d "$(SHAREDIR)" "$(DOCDIR)"
	install -m 0644 cookiecutter.json "$(SHAREDIR)/cookiecutter.json"
	cp -R "{{cookiecutter.project_name}}" "$(SHAREDIR)/"
	install -m 0644 README.md CHANGELOG.md LICENSE LICENSE-APACHE LICENSE-MIT "$(DOCDIR)/"

uninstall:
	rm -rf "$(SHAREDIR)" "$(DOCDIR)"
