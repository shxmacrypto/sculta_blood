{
  description = "Sculta — headless 3D polyhedral modeling engine, CLI, MCP server and CAD tools (Blood port)";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs }:
    let
      bloodVersion = "0.0.26";
      # Release archives of the Blood compiler and their SHA-256.
      bloodArchives = {
        "x86_64-linux" = { host = "linux-x86_64"; sha256 = "48d8559540831112ae35d5699db990eec5176566eee8e3ac29505fd34e62c1e6"; };
        "aarch64-linux" = { host = "linux-arm64"; sha256 = "5dfb7513c951b806aa32caf6c2bfedefd07e509571634624f5f27062ad219870"; };
        "aarch64-darwin" = { host = "macos-arm64"; sha256 = "d057a989731a975d68da322a5cee546b72dff5a0553ae9a7df0bf3cdbe2bf028"; };
      };
      forAllSystems = f:
        nixpkgs.lib.genAttrs (builtins.attrNames bloodArchives) (system: f system nixpkgs.legacyPackages.${system});

      toolchain = system: pkgs:
        let archive = bloodArchives.${system}; in
        pkgs.stdenv.mkDerivation {
          pname = "blood";
          version = bloodVersion;
          src = pkgs.fetchurl {
            url = "https://github.com/anomalyco/blood/releases/download/v${bloodVersion}/blood-${bloodVersion}-${archive.host}.tar.gz";
            inherit (archive) sha256;
          };
          sourceRoot = ".";
          nativeBuildInputs = pkgs.lib.optionals pkgs.stdenv.isLinux [ pkgs.autoPatchelfHook ];
          buildInputs = pkgs.lib.optionals pkgs.stdenv.isLinux [ pkgs.stdenv.cc.cc.lib pkgs.zlib ];
          dontStrip = true;
          installPhase = ''
            mkdir -p $out/libexec/blood $out/bin
            cp -r . $out/libexec/blood
            ln -s $out/libexec/blood/blood $out/bin/blood
          '';
        };

      build = system: pkgs: { pname, programs }:
        pkgs.stdenv.mkDerivation {
          inherit pname;
          version = "0.7.0";
          src = self;
          nativeBuildInputs = [ (toolchain system pkgs) pkgs.llvmPackages.clang pkgs.llvmPackages.lld ];
          buildPhase = ''
            export HOME=$TMPDIR
            export BLOOD_CC=${pkgs.llvmPackages.clang}/bin/clang
            ${pkgs.lib.concatMapStrings (name: ''
              blood build -o out/${name} --release sculta.${if name == "sculta" then "cli" else pkgs.lib.removePrefix "sculta-" name}.main
            '') programs}
          '';
          installPhase = ''
            mkdir -p $out/bin
            cp out/* $out/bin/
          '';
          meta = with pkgs.lib; {
            description = "Headless 3D polyhedral modeling engine for AI agents";
            homepage = "https://github.com/shxmacrypto/sculta_blood";
            license = licenses.mit;
            mainProgram = builtins.head programs;
          };
        };
    in
    {
      packages = forAllSystems (system: pkgs:
        let
          sculta = build system pkgs { pname = "sculta"; programs = [ "sculta" ]; };
          sculta-tools = build system pkgs {
            pname = "sculta-tools";
            programs = [ "sculta-print" "sculta-cad" "sculta-sheet" "sculta-fem" ];
          };
        in
        {
          default = sculta;
          inherit sculta sculta-tools;
        });

      devShells = forAllSystems (system: pkgs: {
        default = pkgs.mkShell {
          packages = [ (toolchain system pkgs) pkgs.llvmPackages.clang pkgs.llvmPackages.lld pkgs.nodejs_22 pkgs.python3 ];
          BLOOD_CC = "${pkgs.llvmPackages.clang}/bin/clang";
        };
      });
    };
}
