Name:           perl-Authen-SASL
Version:        2.1900
Release:        1%{?dist}
Summary:        SASL Authentication framework for Perl
Summary(ru):    SASL-фреймворк аутентификации для Perl

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Authen-SASL
Source0:        https://cpan.metacpan.org/authors/id/E/EH/EHUELS/Authen-SASL-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Test::More)

Requires:       perl(Tie::Handle)

%{?perl_default_filter}

%description
SASL is a generic mechanism for authentication used by several network
protocols. Authen::SASL provides an implementation framework that all protocols
should be able to share.

%description -l ru
SASL — универсальный механизм аутентификации, используемый несколькими сетевыми
протоколами. Authen::SASL предоставляет фреймворк реализации, который может
разделяться разными протоколами.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(Carp)
Requires:       perl(Digest::HMAC_MD5)
Requires:       perl(Digest::MD5)
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов из %{name}. Запуск: "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n Authen-SASL-%{version}

# RU: Приводим права на примеры к неисполняемым (скрипты тестов правим отдельно).
# EN: Normalize example permissions to non-executable (test scripts handled separately).
chmod -c a-x eg/* || :

# RU: Помогаем генераторам распознать Perl-скрипты.
# EN: Help generators recognize Perl scripts.
find t -type f \( -name '*.t' -o -name '*.pl' \) -print0 | while IFS= read -r -d '' F; do
    perl -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

# RU: Удаляем мусорные файлы Perl и приводим права (правило NiceOS).
# EN: Remove Perl packaging litter and fix permissions (NiceOS rule).
find %{buildroot} -type f -name perllocal.pod -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

# RU: Устанавливаем тесты отдельным раннером.
# EN: Install tests with a dedicated runner.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/
rm -f %{buildroot}%{_libexecdir}/%{name}/t/author-pod-syntax.t

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
set -e
cd %{_libexecdir}/%{name} && exec prove -I . -r -j "$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%check
# RU: Авторские тесты отключаем.
# EN: Disable author tests.
unset AUTHOR_TESTING
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc api.txt Changes eg README

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 2.1900-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
