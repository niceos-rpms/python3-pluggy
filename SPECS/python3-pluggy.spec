Name:           python3-pluggy
Version:        1.5.0
Release:        1%{?dist}
Summary:        A plugin management and development tool for Python
Summary(ru):    Набор инструментов для создания и управления плагинами на Python

License:        MIT
URL:            https://pypi.org/project/pluggy/
Source0:        https://files.pythonhosted.org/packages/source/p/pluggy/pluggy-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-packaging
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm

Requires:       python3

Provides:       python3dist(pluggy) = %{version}-%{release}

%description
pluggy is a Python library that provides a lightweight, extensible plugin
system. It offers a hook-based mechanism for registering and calling plugins,
and is widely used by projects such as pytest to enable flexible extensibility.

%description -l ru
pluggy — библиотека Python, предоставляющая лёгкую и расширяемую инфраструктуру
плагинов. Она реализует механизм «хуков» для регистрации и вызова плагинов и
широко используется, например, в pytest, для обеспечения гибкой расширяемости.

%prep
%autosetup -p1 -n pluggy-%{version}

%build
%py3_build

%install
%py3_install
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
