Name:           sccache
Version:        0.17.0
Release:        0
Summary:        Compiler wrapper which avoids compilation by utilizing a local or remote cache.
License:        Apache-2.0
URL:            https://github.com/direc85/sccache.git
Source0:        %{name}-%{version}.tar.xz
Source1:        vendor.tar.xz
BuildRequires:  rust >= 1.85
BuildRequires:  cargo
BuildRequires:  pkgconfig(openssl)

%include rpm/rust-header.inc

%description
Sccache is a ccache-like tool. It is used as a compiler wrapper and avoids
compilation when possible. Sccache has the capability to utilize caching in
remote storage environments, including local and various cloud storage options.

%prep
%autosetup -n %{name}-%{version}/%{name}

%build
%include rpm/rust-env.inc

%if 0%{?features:1}
FEATURES="--no-default-features --features %{features}"
%endif

cargo build -j1 --release --offline --locked -v $FEATURES

%install
%include rpm/rust-env.inc
mkdir -p %{buildroot}%{_bindir}
install -m 0755 target/$SB2_RUST_TARGET_TRIPLE/release/%{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%{_bindir}/%{name}
