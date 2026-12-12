%define module  anyjson

Summary:    Python wrapper for JSON implementations
Name:       python-%{module}
Version:    0.3.3
Release:    6
Source0:    http://pypi.python.org/packages/source/a/anyjson/anyjson-%{version}.tar.gz
# setuptools rejects use_2to3, and the module is still Python 2 syntax.
Patch0:     anyjson-0.3.3-python3.patch
License:    BSD
Group:      Development/Python
Url:        https://bitbucket.org/runeh/anyjson
Suggests:	python-simplejson
BuildRequires:	pkgconfig(python)
BuildRequires:	python-setuptools
BuildArch: noarch
%rename	python3-anyjson

%description
Anyjson loads whichever is the fastest JSON module installed and provides
a uniform API regardless of which JSON implementation is used.

Originally part of carrot (http://github.com/ask/carrot/)

%prep
%setup -q -c
%autopatch -p0

mv %{module}-%{version} python3

%build
pushd python3
python setup.py build
popd

%install
pushd python3
python setup.py install --root=%{buildroot}
popd

%files -n python-anyjson
%doc python3/README
%{python_sitelib}/*.egg-info
%{python_sitelib}/%{module}
