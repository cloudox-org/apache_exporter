%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: apache_exporter
Version: 1.1.3
Release: 1%{?dist}
Summary: Prometheus exporter for Apache web server metrics
License: MIT
URL:     https://github.com/Lusitaniae/apache_exporter

Source0: https://github.com/Lusitaniae/apache_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for Apache mod_status statistics.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.1.3-1
- Update to 1.1.3
- Publish RPMs as GitHub release assets instead of copying them over SSH
- [CHANGE] ci: Migrate to prometheus/promci v0.10.0 #318
- [BUGFIX] collector: Reset apache_info so upgrades don't leave the old version #316
- [BUGFIX] collector: Parse M/G-suffixed proxy balancer Sent/Rcvd values #317
- [DEPS] Bump exporter-toolkit to 0.20.0, client_golang to 1.25.0 and common to 0.73.1 #308 #310 #313
- 1.1.2 release notes:
- [SECURITY] Rebuild with Go 1.26.10 and update golang.org/x/net to v0.62.0, golang.org/x/crypto to v0.58.0 and golang.org/x/text to v0.43.0 to resolve stdlib and dependency advisories, including GO-2026-6604, GO-2026-6612 and GO-2026-6809 #311 #312
- [CHANGE] Building from source now requires Go 1.26 or newer
- [BUGFIX] README: Fix the --web.config.file flag name and the Grafana dashboard link, and sync the flag help with --help #314
- [DEPS] Bump prometheus/common to 0.69.0 #296
* Thu Jul 23 2026 Ivan Garcia <igarcia@cloudox.org> - 1.1.1-1
- Initial packaging for the 1.1.1 branch
- Bump Go toolchain to 1.25.11 to resolve stdlib CVEs (v1.1.1)
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 1.0.12-1
- Initial packaging for the 1.0.12 branch
