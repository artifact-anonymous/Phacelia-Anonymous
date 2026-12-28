# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：e/main amd64 Packages [8066 kB]。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`provisioning_failed`
- 环境：`unknown`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
e/main amd64 Packages [8066 kB]
Get:5 https://deb.debian.org/debian-security bullseye-security/main amd64 Packages [475 kB]
Get:6 https://deb.debian.org/debian bullseye-updates/main amd64 Packages [18.8 kB]
Fetched 8706 kB in 5s (1800 kB/s)
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
0 upgraded, 0 newly installed, 0 to remove and 48 not upgraded.
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Inst perl-base [5.32.1-4+deb11u2] (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-base (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Inst libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Inst libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Inst librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Inst libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Inst liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Inst git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Conf libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Conf libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Conf librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Conf libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Conf liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Conf git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
Hit:1 https://deb.debian.org/debian bullseye InRelease
Hit:2 https://deb.debian.org/debian-security bullseye-security InRelease
Hit:3 https://deb.debian.org/debian bullseye-updates InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

```

L2 测试收集：

```text
e/main amd64 Packages [8066 kB]
Get:5 https://deb.debian.org/debian-security bullseye-security/main amd64 Packages [475 kB]
Get:6 https://deb.debian.org/debian bullseye-updates/main amd64 Packages [18.8 kB]
Fetched 8706 kB in 5s (1800 kB/s)
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
0 upgraded, 0 newly installed, 0 to remove and 48 not upgraded.
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Inst perl-base [5.32.1-4+deb11u2] (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-base (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Inst libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Inst libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Inst librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Inst libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Inst liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Inst git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Conf libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Conf libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Conf librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Conf libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Conf liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Conf git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
Hit:1 https://deb.debian.org/debian bullseye InRelease
Hit:2 https://deb.debian.org/debian-security bullseye-security InRelease
Hit:3 https://deb.debian.org/debian bullseye-updates InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

```

L3 测试执行：

```text
e/main amd64 Packages [8066 kB]
Get:5 https://deb.debian.org/debian-security bullseye-security/main amd64 Packages [475 kB]
Get:6 https://deb.debian.org/debian bullseye-updates/main amd64 Packages [18.8 kB]
Fetched 8706 kB in 5s (1800 kB/s)
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
0 upgraded, 0 newly installed, 0 to remove and 48 not upgraded.
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Inst perl-base [5.32.1-4+deb11u2] (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-base (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Inst libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Inst libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Inst librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Inst libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Inst liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Inst git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Conf libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Conf libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Conf librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Conf libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Conf liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Conf git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
Hit:1 https://deb.debian.org/debian bullseye InRelease
Hit:2 https://deb.debian.org/debian-security bullseye-security InRelease
Hit:3 https://deb.debian.org/debian bullseye-updates InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

```


评测阶段：`candidate`

- e/main amd64 Packages [8066 kB]
Get:5 https://deb.debian.org/debian-security bullseye-security/main amd64 Packages [475 kB]
Get:6 https://deb.debian.org/debian bullseye-updates/main amd64 Packages [18.8 kB]
Fetched 8706 kB in 5s (1800 kB/s)
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
0 upgraded, 0 newly installed, 0 to remove and 48 not upgraded.
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Inst perl-base [5.32.1-4+deb11u2] (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-base (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Inst libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Inst libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Inst libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Inst libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Inst librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Inst libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Inst libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Inst liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Inst git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Inst git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl-modules-5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf libgdbm-compat4 (1.19-2 Debian:11.11/oldoldstable [amd64])
Conf libperl5.32 (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf perl (5.32.1-4+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Conf libbrotli1 (1.0.9-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libsasl2-modules-db (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libsasl2-2 (2.1.27+dfsg-2.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libldap-2.4-2 (2.4.57+dfsg-3+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libnghttp2-14 (1.43.0-1+deb11u3 Debian-Security:11/oldoldstable-security [amd64])
Conf libpsl5 (0.21.0-1.2 Debian:11.11/oldoldstable [amd64])
Conf librtmp1 (2.4+20151223.gitfa8646d.1-2+b2 Debian:11.11/oldoldstable [amd64])
Conf libssh2-1 (1.9.0-2+deb11u1 Debian:11.11/oldoldstable [amd64])
Conf libcurl3-gnutls (7.74.0-1.3+deb11u16 Debian-Security:11/oldoldstable-security [amd64])
Conf liberror-perl (0.17029-1 Debian:11.11/oldoldstable [all])
Conf git-man (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [all])
Conf git (1:2.30.2-1+deb11u5 Debian-Security:11/oldoldstable-security [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
Hit:1 https://deb.debian.org/debian bullseye InRelease
Hit:2 https://deb.debian.org/debian-security bullseye-security InRelease
Hit:3 https://deb.debian.org/debian bullseye-updates InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-base perl-modules-5.32
Suggested packages:
  gettext-base git-daemon-run | git-daemon-sysvinit git-doc git-el git-email
  git-gui gitk gitweb git-cvs git-mediawiki git-svn sensible-utils perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  patch less ssh-client libldap-common publicsuffix libsasl2-modules
The following NEW packages will be installed:
  git git-man libbrotli1 libcurl3-gnutls liberror-perl libgdbm-compat4
  libldap-2.4-2 libnghttp2-14 libperl5.32 libpsl5 librtmp1 libsasl2-2
  libsasl2-modules-db libssh2-1 perl perl-modules-5.32
The following packages will be upgraded:
  perl-base
1 upgraded, 16 newly installed, 0 to remove and 47 not upgraded.
Need to get 16.7 MB/17.7 MB of archives.
After this operation, 88.5 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.21 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.21 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.21 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.21 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 5 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
