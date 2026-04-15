%define		package	String
%define		php_min_version 8.2
Summary:	Symfony String Component
Name:		php-symfony-String
Version:	7.2.9
Release:	2
License:	MIT
Group:		Development/Languages/PHP
Source0:	https://github.com/symfony/string/archive/v%{version}/string-%{version}.tar.gz
# Source0-md5:	bbabb7bca5996a7b465adf264f9a0cac
URL:		https://symfony.com/doc/current/components/string.html
BuildRequires:	phpab
BuildRequires:	rpmbuild(macros) >= 1.610
Requires:	php(core) >= %{php_min_version}
Requires:	php(ctype)
Requires:	php(intl)
Requires:	php(mbstring)
Requires:	php(pcre)
Requires:	php(spl)
Requires:	php-dirs >= 1.6
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The String component provides an object-oriented API to strings and
deals with bytes, UTF-8 code points and grapheme clusters in a unified
way.

%prep
%setup -q -n string-%{version}

%build
phpab -n -e '*/Tests/*' -o autoload.php .

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Component/%{package}
cp -a *.php */ $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Component/%{package}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%dir %{php_data_dir}/Symfony/Component/String
%{php_data_dir}/Symfony/Component/String/*.php
%{php_data_dir}/Symfony/Component/String/Exception
%{php_data_dir}/Symfony/Component/String/Inflector
%{php_data_dir}/Symfony/Component/String/Resources
%{php_data_dir}/Symfony/Component/String/Slugger
