# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
Name:           pain001-plugin-template
Version:        0.0.97
Release:        1%{?dist}
Summary:        Cookiecutter scaffold for a pain001 loader plugin
License:        Apache-2.0 OR MIT
URL:            https://github.com/sebastienrousseau/pain001-plugin-template
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch

%description
Cookiecutter scaffold generating an installable pain001 loader plugin with
streaming support and executable contract tests.

%prep
%autosetup

%install
make -f GNUmakefile PREFIX=%{_prefix} DESTDIR=%{buildroot} install

%files
%license LICENSE LICENSE-APACHE LICENSE-MIT
%{_datadir}/pain001-plugin-template
%{_docdir}/pain001-plugin-template
