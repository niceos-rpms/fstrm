%global _hardened_build 1
%{!?_pkgdocdir: %global _pkgdocdir %{_docdir}/%{name}-%{version}}

Name:           fstrm
Version:        0.6.1
Release:        1%{?dist}
License:        MIT AND NTP
URL:            https://github.com/farsightsec/fstrm
Source0:        https://dl.farsightsecurity.com/dist/%{name}/%{name}-%{version}.tar.gz

Patch1:         https://src.fedoraproject.org/rpms/fstrm/raw/rawhide/f/fstrm-0.6.1-Fix-deadcode-and-check-return-code.patch
Patch2:         https://src.fedoraproject.org/rpms/fstrm/raw/rawhide/f/fstrm-0.6.1-Invalid-dereference.patch
Patch3:         https://src.fedoraproject.org/rpms/fstrm/raw/rawhide/f/fstrm-0.6.1-Possible-resource-leak-fix.patch
Patch4:         https://src.fedoraproject.org/rpms/fstrm/raw/rawhide/f/fstrm-0.6.1-Fix-CLANG_WARNING.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Summary:        Frame Streams implementation in C
Summary(ru):    Реализация протокола Frame Streams на C

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  doxygen
BuildRequires:  libevent-devel
BuildRequires:  libtool
BuildRequires:  make

Provides:       bundled(libmy)

%description
fstrm is an optimized C implementation of the Frame Streams data transport
protocol. It provides APIs for building dedicated I/O threads and
asynchronously submitting data frames for reliable transport over various
transports.

%description -l ru
fstrm — оптимизированная реализация протокола передачи данных Frame Streams на C.
Библиотека предоставляет API для организации выделенного I/O-потока и
асинхронной отправки кадров данных для надёжной передачи по различным
транспортам.

%package utils
Summary:        Utilities for working with fstrm
Summary(ru):    Утилиты для работы с fstrm
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-utils
This subpackage contains command-line utilities for receiving, replaying,
and debugging Frame Streams.

%description -l ru -n %{name}-utils
Подпакет содержит утилиты командной строки для приёма, проигрывания и отладки
потоков Frame Streams.

%package devel
Summary:        Development files for the fstrm library
Summary(ru):    Файлы для разработки с библиотекой fstrm
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files and development resources for building applications against
the fstrm library.

%description -l ru -n %{name}-devel
Заголовочные файлы и ресурсы разработчика для сборки приложений, использующих
библиотеку fstrm.

%package doc
Summary:        API documentation for fstrm
Summary(ru):    Документация API для fstrm
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-doc
Doxygen-generated HTML documentation for the fstrm library.

%description -l ru -n %{name}-doc
HTML-документация (Doxygen) для библиотеки fstrm.

%prep
%autosetup -p1
autoreconf -fi

%build
%configure --disable-static
%make_build
make html

%install
%make_install
rm -f %{buildroot}%{_libdir}/libfstrm.la

# RU: Установка HTML-документации (Doxygen) в каталог документации пакета.
# EN: Install Doxygen HTML documentation into the package documentation directory.
install -d %{buildroot}%{_pkgdocdir}
cp -a html %{buildroot}%{_pkgdocdir}/html

%check
make check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYRIGHT LICENSE
%exclude %{_pkgdocdir}/html
%attr(0755,root,root) %{_libdir}/libfstrm.so.*

%files -n %{name}-utils
%{_bindir}/fstrm_capture
%{_bindir}/fstrm_dump
%{_bindir}/fstrm_replay
%{_mandir}/man1/fstrm_*.1*

%files -n %{name}-devel
%doc README.md
%{_includedir}/fstrm.h
%{_includedir}/fstrm/
%{_libdir}/libfstrm.so
%{_libdir}/pkgconfig/libfstrm.pc

%files -n %{name}-doc
%doc %{_pkgdocdir}/html

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.6.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
