%global debug_package %{nil}
%define ver 2.1.0

Name:           borxplo
Version:        %{ver}
Release:        1%{?dist}
Summary:        borXplo makes it easy to back up your data with BorgBackup, a deduplicating backup program.

License:        MIT
URL:            https://github.com/Marioexplo/borXplo
Source0:        https://github.com/Marioexplo/borXplo/archive/refs/tags/v%{ver}.tar.gz

Requires:       borgbackup

BuildRequires:  python3.13

%description
Backup your data with the efficiency of BorgBackup and the ease of writing a JSON config

%prep
%setup -q -n borXplo-%{ver}

%build
python3.13 -m venv .venv
. .venv/bin/activate
pip install pyinstaller -r requirements.txt
pyinstaller borXplo.spec -y

%install
mkdir -p %{buildroot}%{_bindir}
cp -P package/bin_link %{buildroot}%{_bindir}/borxplo

mkdir -p %{buildroot}/opt
cp -r dist/borxplo %{buildroot}/opt

%files
%doc README.md
%license LICENSE package/third-party-licenses
%{_bindir}/borxplo
/opt/borxplo
