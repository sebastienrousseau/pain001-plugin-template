# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
{
  description = "pain001-plugin-template: Cookiecutter scaffold for pain001 loader plugins";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
    in {
      packages = forAllSystems (system:
        let
          pkgs = import nixpkgs { inherit system; };
        in {
          default = pkgs.stdenvNoCC.mkDerivation {
            pname = "pain001-plugin-template";
            version = "0.0.97";
            src = ./../..;
            installPhase = ''
              mkdir -p $out/share/pain001-plugin-template
              cp -R cookiecutter.json "{{cookiecutter.project_name}}" $out/share/pain001-plugin-template/
            '';
          };
        });
    };
}
