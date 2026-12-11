# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT

class Pain001PluginTemplate < Formula
  desc "Cookiecutter scaffold for a pain001 loader plugin"
  homepage "https://github.com/sebastienrousseau/pain001-plugin-template"
  url "https://github.com/sebastienrousseau/pain001-plugin-template/archive/refs/tags/v0.0.97.tar.gz"
  version "0.0.97"
  license any_of: ["Apache-2.0", "MIT"]

  def install
    pkgshare.install "cookiecutter.json", "{{cookiecutter.project_name}}"
    doc.install "README.md", "CHANGELOG.md"
  end

  test do
    assert_predicate pkgshare/"cookiecutter.json", :exist?
  end
end
