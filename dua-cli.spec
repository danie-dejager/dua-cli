%define name dua
%define version 3.2.0
%define release 1%{?dist}

Summary: View disk space usage and delete unwanted data, fast.
Name:    %{name}
Version: %{version}
Release: %{release}
License: MIT
URL: https://github.com/Byron/dua-cli
Source0: https://github.com/Byron/dua-cli/archive/refs/tags/v%{version}.tar.gz

%define debug_package %{nil}
%undefine _package_note_file

BuildRequires: curl
BuildRequires: gcc

%description
View disk space usage and delete unwanted data, fast.

%package zsh
Summary: Zsh completions for %{name}
Requires: %{name} = %{version}-%{release}

%description zsh
Zsh shell completions for %{name}.

%package fish
Summary: Fish completions for %{name}
Requires: %{name} = %{version}-%{release}

%description fish
Fish shell completions for %{name}.

%prep
%setup -q -n dua-cli-%{version}

%build
# Install Rust using curl
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
export PATH="$PATH:$HOME/.cargo/bin"
cargo build --release

%install
# Create the necessary directory structure in the buildroot
install -D -m 755 target/release/dua %{buildroot}%{_bindir}/dua

# Generate completion scripts
mkdir -p completions
./target/release/dua completions bash > completions/dua.bash
./target/release/dua completions zsh  > completions/_dua
./target/release/dua completions fish > completions/dua.fish

# Install bash completions
install -D -m 644 completions/dua.bash %{buildroot}%{_datadir}/bash-completion/completions/dua

# Install zsh completions
install -D -m 644 completions/_dua %{buildroot}%{_datadir}/zsh/site-functions/_dua

# Install fish completions
install -D -m 644 completions/dua.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/dua.fish

%files
%license LICENSE
%{_bindir}/dua
%{_datadir}/bash-completion/completions/dua

%files zsh
%{_datadir}/zsh/site-functions/_dua

%files fish
%{_datadir}/fish/vendor_completions.d/dua.fish

%changelog
* Mon Dec 14 2026 - Danie de Jager - 3.2.0-1
* Fri Dec 04 2026 - Danie de Jager - 3.1.1-1
* Thu Dec 03 2026 - Danie de Jager - 3.1.0-1
* Sun Nov 15 2026 - Danie de Jager - 3.0.3-1
* Tue Nov 10 2026 - Danie de Jager - 3.0.1-1
* Mon Nov 02 2026 - Danie de Jager - 3.0.0-1
* Fri Oct 16 2026 - Danie de Jager - 2.46.0-1
* Wed Sep 30 2026 - Danie de Jager - 2.45.1-1
* Sun Sep 13 2026 - Danie de Jager - 2.45.0-1
* Mon Aug 31 2026 - Danie de Jager - 2.44.0-1
* Wed Aug 26 2026 - Danie de Jager - 2.43.0-1
* Mon Aug 17 2026 - Danie de Jager - 2.42.1-1
* Wed Aug 05 2026 - Danie de Jager - 2.41.1-1
* Tue Aug 04 2026 - Danie de Jager - 2.41.0-1
* Mon Aug 03 2026 - Danie de Jager - 2.40.1-1
* Thu Jul 30 2026 - Danie de Jager - 2.39.1-1
* Tue Jul 28 2026 - Danie de Jager - 2.39.0-1
* Mon Jul 20 2026 - Danie de Jager - 2.38.1-1
* Wed Jul 15 2026 - Danie de Jager - 2.38.0-1
* Mon Jul 13 2026 - Danie de Jager - 2.37.1-1
* Wed Jun 24 2026 - Danie de Jager - 2.37.0-1
* Wed Jun 17 2026 - Danie de Jager - 2.36.0-1
* Wed Jun 17 2026 - Danie de Jager - 2.35.0-1
* Thu Jun 11 2026 - Danie de Jager - 2.34.0-3
* Wed Apr 15 2026 - Danie de Jager - 2.34.0-2
* Sat Feb 21 2026 - Danie de Jager - 2.34.0-1
* Tue Jan 6 2026 - Danie de Jager - 2.33.0-1
* Fri Dec 5 2025 - Danie de Jager - 2.32.2-2
* Tue Oct 28 2025 - Danie de Jager - 2.32.2-1
* Mon Sep 15 2025 - Danie de Jager - 2.32.0-1
* Sun Sep 14 2025 - Danie de Jager - 2.31.0-2
* Wed Aug 6 2025 - Danie de Jager - 2.31.0-1
* Sat Jul 26 2025 - Danie de Jager - 2.30.1-2
* Sun May 11 2025 - Danie de Jager - 2.30.1-1
* Wed Feb 26 2025 - Danie de Jager - 2.30.0-2
* Tue Jan 28 2025 - Danie de Jager - 2.30.0-1
* Fri Dec 27 2024 - Danie de Jager - 2.29.4-2
* Sun Nov 3 2024 - Danie de Jager - 2.29.4-1
* Thu Sep 12 2024 Danie de Jager - 2.29.2-2
* Sun Aug 11 2024 Danie de Jager - 2.29.2-1
* Thu Jul 4 2024 Danie de Jager - 2.29.0-4
* Sat May 11 2024 Danie de Jager - 2.29.0-3
- Built with rustc 1.78.0
* Mon May 6 2024 Danie de Jager - 2.29.0-2
- Built with rustc 1.77.2
* Sun Mar 10 2024 Danie de Jager - 2.29.0-1
* Thu Jan 25 2024 Danie de Jager - 2.28.0-2
- Initial RPM build
