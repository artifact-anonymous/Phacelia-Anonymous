# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Conf librdmacm1 (33.2-1 Debian:11.11/oldoldstable [amd64])。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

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
Conf librdmacm1 (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libfabric1 (1.11.0-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc15 (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnuma-dev (2.0.12-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libltdl7 (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libltdl-dev (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-dev (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libpciaccess0 (0.16-1 Debian:11.11/oldoldstable [amd64])
Conf libxau6 (1:1.0.9-1 Debian:11.11/oldoldstable [amd64])
Conf libxdmcp6 (1:1.1.2-3 Debian:11.11/oldoldstable [amd64])
Conf libxcb1 (1.14-3 Debian:11.11/oldoldstable [amd64])
Conf libx11-data (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [all])
Conf libx11-6 (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libxext6 (2:1.3.3-1.1 Debian:11.11/oldoldstable [amd64])
Conf libxnvctrl0 (535.309.01-0+deb11u1 Debian-Security:11/oldoldstable-security [amd64])
Conf ocl-icd-libopencl1 (2.2.14-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-plugins (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnl-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libnl-route-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libibverbs-dev (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libjs-jquery (3.5.1+dfsg+~3.5.5-7 Debian:11.11/oldoldstable [all])
Conf libjs-jquery-ui (1.12.1+dfsg-8+deb11u2 Debian:11.11/oldoldstable [all])
Conf libpmix2 (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libucx0 (1.10.1~rc1+really.1.10.0-1 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi3 (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf openmpi-common (4.1.0-10 Debian:11.11/oldoldstable [all])
Conf zlib1g-dev (1:1.2.11.dfsg-2+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libpmix-dev (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf openmpi-bin (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi-dev (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake-data cpp-10 gcc-10 gfortran-10 git-man
  ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils libbrotli1
  libbsd0 libc-dev-bin libc6 libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libncursesw6 libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200
  libnl-route-3-dev libnsl-dev libnuma-dev libnuma1 libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtinfo6 libtirpc-dev libtsan0
  libubsan1 libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6
  libxext6 libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1
  openmpi-common openssh-client perl perl-base perl-modules-5.32 procps zlib1g
  zlib1g-dev
Suggested packages:
  autoconf-archive gnu-standards autoconf-doc libtool gettext binutils-doc
  cmake-doc ninja-build gcc-10-locales gcc-10-multilib gcc-10-doc
  gfortran-10-multilib gfortran-10-doc libcoarrays-dev gettext-base
  git-daemon-run | git-daemon-sysvinit git-doc git-el git-email git-gui gitk
  gitweb git-cvs git-mediawiki git-svn lrzip glibc-doc libc-l10n locales
  manpages-dev libhwloc-contrib-plugins libjs-jquery-ui-docs libtool-doc
  openmpi-doc pciutils sensible-utils m4-doc opencl-icd gfortran
  | fortran-compiler keychain libpam-ssh monkeysphere ssh-askpass perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  gcc make patch less manpages manpages-dev libc-devtools libnss-nis
  libnss-nisplus javascript-common libldap-common libtool libgpm2
  libcoarrays-openmpi-dev publicsuffix libsasl2-modules xauth psmisc
The following NEW packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake cmake-data cpp-10 gcc-10 gfortran-10 git
  git-man ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils
  libbrotli1 libbsd0 libc-dev-bin libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200 libnl-route-3-dev
  libnsl-dev libnuma-dev libnuma1 libopenmpi-dev libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtirpc-dev libtsan0 libubsan1
  libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6 libxext6
  libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1 openmpi-bin
  openmpi-common openssh-client perl perl-modules-5.32 procps zlib1g-dev
The following packages will be upgraded:
  libc6 libncursesw6 libtinfo6 perl-base zlib1g
5 upgraded, 112 newly installed, 0 to remove and 45 not upgraded.
Need to get 35.0 MB/112 MB of archives.
After this operation, 435 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6 amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 openssh-client amd64 1:8.4p1-5+deb11u7
  404  Not Found [IP: 198.18.0.19 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 libicu67 amd64 67.1-7+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 libxml2 amd64 2.9.10+dfsg-6.7+deb11u10
  404  Not Found [IP: 198.18.0.19 443]
Err:9 https://deb.debian.org/debian-security bullseye-security/main amd64 libarchive13 amd64 3.4.3-2+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:10 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.19 443]
Err:11 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl4 amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:12 https://deb.debian.org/debian-security bullseye-security/main amd64 libc-dev-bin amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:13 https://deb.debian.org/debian-security bullseye-security/main amd64 linux-libc-dev amd64 5.10.262-1
  404  Not Found [IP: 198.18.0.19 443]
Err:14 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6-dev amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:15 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:16 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:17 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:18 https://deb.debian.org/debian-security bullseye-security/main amd64 libxnvctrl0 amd64 535.309.01-0+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/o/openssh/openssh-client_8.4p1-5%2bdeb11u7_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/i/icu/libicu67_67.1-7%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/libx/libxml2/libxml2_2.9.10%2bdfsg-6.7%2bdeb11u10_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/liba/libarchive/libarchive13_3.4.3-2%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl4_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc-dev-bin_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/l/linux/linux-libc-dev_5.10.262-1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6-dev_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

```

L2 测试收集：

```text
Conf librdmacm1 (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libfabric1 (1.11.0-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc15 (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnuma-dev (2.0.12-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libltdl7 (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libltdl-dev (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-dev (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libpciaccess0 (0.16-1 Debian:11.11/oldoldstable [amd64])
Conf libxau6 (1:1.0.9-1 Debian:11.11/oldoldstable [amd64])
Conf libxdmcp6 (1:1.1.2-3 Debian:11.11/oldoldstable [amd64])
Conf libxcb1 (1.14-3 Debian:11.11/oldoldstable [amd64])
Conf libx11-data (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [all])
Conf libx11-6 (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libxext6 (2:1.3.3-1.1 Debian:11.11/oldoldstable [amd64])
Conf libxnvctrl0 (535.309.01-0+deb11u1 Debian-Security:11/oldoldstable-security [amd64])
Conf ocl-icd-libopencl1 (2.2.14-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-plugins (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnl-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libnl-route-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libibverbs-dev (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libjs-jquery (3.5.1+dfsg+~3.5.5-7 Debian:11.11/oldoldstable [all])
Conf libjs-jquery-ui (1.12.1+dfsg-8+deb11u2 Debian:11.11/oldoldstable [all])
Conf libpmix2 (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libucx0 (1.10.1~rc1+really.1.10.0-1 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi3 (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf openmpi-common (4.1.0-10 Debian:11.11/oldoldstable [all])
Conf zlib1g-dev (1:1.2.11.dfsg-2+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libpmix-dev (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf openmpi-bin (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi-dev (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake-data cpp-10 gcc-10 gfortran-10 git-man
  ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils libbrotli1
  libbsd0 libc-dev-bin libc6 libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libncursesw6 libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200
  libnl-route-3-dev libnsl-dev libnuma-dev libnuma1 libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtinfo6 libtirpc-dev libtsan0
  libubsan1 libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6
  libxext6 libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1
  openmpi-common openssh-client perl perl-base perl-modules-5.32 procps zlib1g
  zlib1g-dev
Suggested packages:
  autoconf-archive gnu-standards autoconf-doc libtool gettext binutils-doc
  cmake-doc ninja-build gcc-10-locales gcc-10-multilib gcc-10-doc
  gfortran-10-multilib gfortran-10-doc libcoarrays-dev gettext-base
  git-daemon-run | git-daemon-sysvinit git-doc git-el git-email git-gui gitk
  gitweb git-cvs git-mediawiki git-svn lrzip glibc-doc libc-l10n locales
  manpages-dev libhwloc-contrib-plugins libjs-jquery-ui-docs libtool-doc
  openmpi-doc pciutils sensible-utils m4-doc opencl-icd gfortran
  | fortran-compiler keychain libpam-ssh monkeysphere ssh-askpass perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  gcc make patch less manpages manpages-dev libc-devtools libnss-nis
  libnss-nisplus javascript-common libldap-common libtool libgpm2
  libcoarrays-openmpi-dev publicsuffix libsasl2-modules xauth psmisc
The following NEW packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake cmake-data cpp-10 gcc-10 gfortran-10 git
  git-man ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils
  libbrotli1 libbsd0 libc-dev-bin libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200 libnl-route-3-dev
  libnsl-dev libnuma-dev libnuma1 libopenmpi-dev libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtirpc-dev libtsan0 libubsan1
  libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6 libxext6
  libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1 openmpi-bin
  openmpi-common openssh-client perl perl-modules-5.32 procps zlib1g-dev
The following packages will be upgraded:
  libc6 libncursesw6 libtinfo6 perl-base zlib1g
5 upgraded, 112 newly installed, 0 to remove and 45 not upgraded.
Need to get 35.0 MB/112 MB of archives.
After this operation, 435 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6 amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 openssh-client amd64 1:8.4p1-5+deb11u7
  404  Not Found [IP: 198.18.0.19 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 libicu67 amd64 67.1-7+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 libxml2 amd64 2.9.10+dfsg-6.7+deb11u10
  404  Not Found [IP: 198.18.0.19 443]
Err:9 https://deb.debian.org/debian-security bullseye-security/main amd64 libarchive13 amd64 3.4.3-2+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:10 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.19 443]
Err:11 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl4 amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:12 https://deb.debian.org/debian-security bullseye-security/main amd64 libc-dev-bin amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:13 https://deb.debian.org/debian-security bullseye-security/main amd64 linux-libc-dev amd64 5.10.262-1
  404  Not Found [IP: 198.18.0.19 443]
Err:14 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6-dev amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:15 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:16 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:17 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:18 https://deb.debian.org/debian-security bullseye-security/main amd64 libxnvctrl0 amd64 535.309.01-0+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/o/openssh/openssh-client_8.4p1-5%2bdeb11u7_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/i/icu/libicu67_67.1-7%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/libx/libxml2/libxml2_2.9.10%2bdfsg-6.7%2bdeb11u10_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/liba/libarchive/libarchive13_3.4.3-2%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl4_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc-dev-bin_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/l/linux/linux-libc-dev_5.10.262-1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6-dev_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

```

L3 测试执行：

```text
Conf librdmacm1 (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libfabric1 (1.11.0-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc15 (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnuma-dev (2.0.12-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libltdl7 (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libltdl-dev (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-dev (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libpciaccess0 (0.16-1 Debian:11.11/oldoldstable [amd64])
Conf libxau6 (1:1.0.9-1 Debian:11.11/oldoldstable [amd64])
Conf libxdmcp6 (1:1.1.2-3 Debian:11.11/oldoldstable [amd64])
Conf libxcb1 (1.14-3 Debian:11.11/oldoldstable [amd64])
Conf libx11-data (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [all])
Conf libx11-6 (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libxext6 (2:1.3.3-1.1 Debian:11.11/oldoldstable [amd64])
Conf libxnvctrl0 (535.309.01-0+deb11u1 Debian-Security:11/oldoldstable-security [amd64])
Conf ocl-icd-libopencl1 (2.2.14-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-plugins (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnl-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libnl-route-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libibverbs-dev (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libjs-jquery (3.5.1+dfsg+~3.5.5-7 Debian:11.11/oldoldstable [all])
Conf libjs-jquery-ui (1.12.1+dfsg-8+deb11u2 Debian:11.11/oldoldstable [all])
Conf libpmix2 (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libucx0 (1.10.1~rc1+really.1.10.0-1 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi3 (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf openmpi-common (4.1.0-10 Debian:11.11/oldoldstable [all])
Conf zlib1g-dev (1:1.2.11.dfsg-2+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libpmix-dev (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf openmpi-bin (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi-dev (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake-data cpp-10 gcc-10 gfortran-10 git-man
  ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils libbrotli1
  libbsd0 libc-dev-bin libc6 libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libncursesw6 libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200
  libnl-route-3-dev libnsl-dev libnuma-dev libnuma1 libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtinfo6 libtirpc-dev libtsan0
  libubsan1 libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6
  libxext6 libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1
  openmpi-common openssh-client perl perl-base perl-modules-5.32 procps zlib1g
  zlib1g-dev
Suggested packages:
  autoconf-archive gnu-standards autoconf-doc libtool gettext binutils-doc
  cmake-doc ninja-build gcc-10-locales gcc-10-multilib gcc-10-doc
  gfortran-10-multilib gfortran-10-doc libcoarrays-dev gettext-base
  git-daemon-run | git-daemon-sysvinit git-doc git-el git-email git-gui gitk
  gitweb git-cvs git-mediawiki git-svn lrzip glibc-doc libc-l10n locales
  manpages-dev libhwloc-contrib-plugins libjs-jquery-ui-docs libtool-doc
  openmpi-doc pciutils sensible-utils m4-doc opencl-icd gfortran
  | fortran-compiler keychain libpam-ssh monkeysphere ssh-askpass perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  gcc make patch less manpages manpages-dev libc-devtools libnss-nis
  libnss-nisplus javascript-common libldap-common libtool libgpm2
  libcoarrays-openmpi-dev publicsuffix libsasl2-modules xauth psmisc
The following NEW packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake cmake-data cpp-10 gcc-10 gfortran-10 git
  git-man ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils
  libbrotli1 libbsd0 libc-dev-bin libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200 libnl-route-3-dev
  libnsl-dev libnuma-dev libnuma1 libopenmpi-dev libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtirpc-dev libtsan0 libubsan1
  libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6 libxext6
  libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1 openmpi-bin
  openmpi-common openssh-client perl perl-modules-5.32 procps zlib1g-dev
The following packages will be upgraded:
  libc6 libncursesw6 libtinfo6 perl-base zlib1g
5 upgraded, 112 newly installed, 0 to remove and 45 not upgraded.
Need to get 35.0 MB/112 MB of archives.
After this operation, 435 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6 amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 openssh-client amd64 1:8.4p1-5+deb11u7
  404  Not Found [IP: 198.18.0.19 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 libicu67 amd64 67.1-7+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 libxml2 amd64 2.9.10+dfsg-6.7+deb11u10
  404  Not Found [IP: 198.18.0.19 443]
Err:9 https://deb.debian.org/debian-security bullseye-security/main amd64 libarchive13 amd64 3.4.3-2+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:10 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.19 443]
Err:11 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl4 amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:12 https://deb.debian.org/debian-security bullseye-security/main amd64 libc-dev-bin amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:13 https://deb.debian.org/debian-security bullseye-security/main amd64 linux-libc-dev amd64 5.10.262-1
  404  Not Found [IP: 198.18.0.19 443]
Err:14 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6-dev amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:15 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:16 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:17 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:18 https://deb.debian.org/debian-security bullseye-security/main amd64 libxnvctrl0 amd64 535.309.01-0+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/o/openssh/openssh-client_8.4p1-5%2bdeb11u7_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/i/icu/libicu67_67.1-7%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/libx/libxml2/libxml2_2.9.10%2bdfsg-6.7%2bdeb11u10_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/liba/libarchive/libarchive13_3.4.3-2%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl4_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc-dev-bin_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/l/linux/linux-libc-dev_5.10.262-1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6-dev_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

```


评测阶段：`candidate`

- Conf librdmacm1 (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libfabric1 (1.11.0-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc15 (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnuma-dev (2.0.12-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libltdl7 (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libltdl-dev (2.4.6-15 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-dev (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libpciaccess0 (0.16-1 Debian:11.11/oldoldstable [amd64])
Conf libxau6 (1:1.0.9-1 Debian:11.11/oldoldstable [amd64])
Conf libxdmcp6 (1:1.1.2-3 Debian:11.11/oldoldstable [amd64])
Conf libxcb1 (1.14-3 Debian:11.11/oldoldstable [amd64])
Conf libx11-data (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [all])
Conf libx11-6 (2:1.7.2-1+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libxext6 (2:1.3.3-1.1 Debian:11.11/oldoldstable [amd64])
Conf libxnvctrl0 (535.309.01-0+deb11u1 Debian-Security:11/oldoldstable-security [amd64])
Conf ocl-icd-libopencl1 (2.2.14-2 Debian:11.11/oldoldstable [amd64])
Conf libhwloc-plugins (2.4.1+dfsg-1 Debian:11.11/oldoldstable [amd64])
Conf libnl-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libnl-route-3-dev (3.4.0-1+b1 Debian:11.11/oldoldstable [amd64])
Conf libibverbs-dev (33.2-1 Debian:11.11/oldoldstable [amd64])
Conf libjs-jquery (3.5.1+dfsg+~3.5.5-7 Debian:11.11/oldoldstable [all])
Conf libjs-jquery-ui (1.12.1+dfsg-8+deb11u2 Debian:11.11/oldoldstable [all])
Conf libpmix2 (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libucx0 (1.10.1~rc1+really.1.10.0-1 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi3 (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf openmpi-common (4.1.0-10 Debian:11.11/oldoldstable [all])
Conf zlib1g-dev (1:1.2.11.dfsg-2+deb11u2 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf libpmix-dev (4.0.0-4.1+deb11u1 Debian:11.11/oldoldstable, Debian-Security:11/oldoldstable-security [amd64])
Conf openmpi-bin (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Conf libopenmpi-dev (4.1.0-10 Debian:11.11/oldoldstable [amd64])
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake-data cpp-10 gcc-10 gfortran-10 git-man
  ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils libbrotli1
  libbsd0 libc-dev-bin libc6 libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libncursesw6 libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200
  libnl-route-3-dev libnsl-dev libnuma-dev libnuma1 libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtinfo6 libtirpc-dev libtsan0
  libubsan1 libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6
  libxext6 libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1
  openmpi-common openssh-client perl perl-base perl-modules-5.32 procps zlib1g
  zlib1g-dev
Suggested packages:
  autoconf-archive gnu-standards autoconf-doc libtool gettext binutils-doc
  cmake-doc ninja-build gcc-10-locales gcc-10-multilib gcc-10-doc
  gfortran-10-multilib gfortran-10-doc libcoarrays-dev gettext-base
  git-daemon-run | git-daemon-sysvinit git-doc git-el git-email git-gui gitk
  gitweb git-cvs git-mediawiki git-svn lrzip glibc-doc libc-l10n locales
  manpages-dev libhwloc-contrib-plugins libjs-jquery-ui-docs libtool-doc
  openmpi-doc pciutils sensible-utils m4-doc opencl-icd gfortran
  | fortran-compiler keychain libpam-ssh monkeysphere ssh-askpass perl-doc
  libterm-readline-gnu-perl | libterm-readline-perl-perl make
  libtap-harness-archive-perl
Recommended packages:
  gcc make patch less manpages manpages-dev libc-devtools libnss-nis
  libnss-nisplus javascript-common libldap-common libtool libgpm2
  libcoarrays-openmpi-dev publicsuffix libsasl2-modules xauth psmisc
The following NEW packages will be installed:
  autoconf automake autotools-dev binutils binutils-common
  binutils-x86-64-linux-gnu cmake cmake-data cpp-10 gcc-10 gfortran-10 git
  git-man ibverbs-providers libarchive13 libasan6 libatomic1 libbinutils
  libbrotli1 libbsd0 libc-dev-bin libc6-dev libcbor0 libcc1-0 libcrypt-dev
  libctf-nobfd0 libctf0 libcurl3-gnutls libcurl4 libedit2 liberror-perl
  libevent-2.1-7 libevent-core-2.1-7 libevent-dev libevent-extra-2.1-7
  libevent-openssl-2.1-7 libevent-pthreads-2.1-7 libfabric1 libfido2-1
  libgcc-10-dev libgdbm-compat4 libgfortran-10-dev libgfortran5 libgomp1
  libhwloc-dev libhwloc-plugins libhwloc15 libibverbs-dev libibverbs1 libicu67
  libisl23 libitm1 libjs-jquery libjs-jquery-ui libjsoncpp24 libldap-2.4-2
  liblsan0 libltdl-dev libltdl7 libmd0 libmpc3 libmpfr6 libncurses6
  libnghttp2-14 libnl-3-200 libnl-3-dev libnl-route-3-200 libnl-route-3-dev
  libnsl-dev libnuma-dev libnuma1 libopenmpi-dev libopenmpi3 libpciaccess0
  libperl5.32 libpmix-dev libpmix2 libprocps8 libpsl5 libpsm-infinipath1
  libpsm2-2 libquadmath0 librdmacm1 librhash0 librtmp1 libsasl2-2
  libsasl2-modules-db libsigsegv2 libssh2-1 libtirpc-dev libtsan0 libubsan1
  libucx0 libuv1 libx11-6 libx11-data libxau6 libxcb1 libxdmcp6 libxext6
  libxml2 libxnvctrl0 linux-libc-dev m4 ocl-icd-libopencl1 openmpi-bin
  openmpi-common openssh-client perl perl-modules-5.32 procps zlib1g-dev
The following packages will be upgraded:
  libc6 libncursesw6 libtinfo6 perl-base zlib1g
5 upgraded, 112 newly installed, 0 to remove and 45 not upgraded.
Need to get 35.0 MB/112 MB of archives.
After this operation, 435 MB of additional disk space will be used.
Err:1 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-base amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:2 https://deb.debian.org/debian-security bullseye-security/main amd64 perl-modules-5.32 all 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:3 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6 amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:4 https://deb.debian.org/debian-security bullseye-security/main amd64 libperl5.32 amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:5 https://deb.debian.org/debian-security bullseye-security/main amd64 perl amd64 5.32.1-4+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:6 https://deb.debian.org/debian-security bullseye-security/main amd64 openssh-client amd64 1:8.4p1-5+deb11u7
  404  Not Found [IP: 198.18.0.19 443]
Err:7 https://deb.debian.org/debian-security bullseye-security/main amd64 libicu67 amd64 67.1-7+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
Err:8 https://deb.debian.org/debian-security bullseye-security/main amd64 libxml2 amd64 2.9.10+dfsg-6.7+deb11u10
  404  Not Found [IP: 198.18.0.19 443]
Err:9 https://deb.debian.org/debian-security bullseye-security/main amd64 libarchive13 amd64 3.4.3-2+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:10 https://deb.debian.org/debian-security bullseye-security/main amd64 libnghttp2-14 amd64 1.43.0-1+deb11u3
  404  Not Found [IP: 198.18.0.19 443]
Err:11 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl4 amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:12 https://deb.debian.org/debian-security bullseye-security/main amd64 libc-dev-bin amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:13 https://deb.debian.org/debian-security bullseye-security/main amd64 linux-libc-dev amd64 5.10.262-1
  404  Not Found [IP: 198.18.0.19 443]
Err:14 https://deb.debian.org/debian-security bullseye-security/main amd64 libc6-dev amd64 2.31-13+deb11u14
  404  Not Found [IP: 198.18.0.19 443]
Err:15 https://deb.debian.org/debian-security bullseye-security/main amd64 libcurl3-gnutls amd64 7.74.0-1.3+deb11u16
  404  Not Found [IP: 198.18.0.19 443]
Err:16 https://deb.debian.org/debian-security bullseye-security/main amd64 git-man all 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:17 https://deb.debian.org/debian-security bullseye-security/main amd64 git amd64 1:2.30.2-1+deb11u5
  404  Not Found [IP: 198.18.0.19 443]
Err:18 https://deb.debian.org/debian-security bullseye-security/main amd64 libxnvctrl0 amd64 535.309.01-0+deb11u1
  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-base_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl-modules-5.32_5.32.1-4%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/libperl5.32_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/p/perl/perl_5.32.1-4%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/o/openssh/openssh-client_8.4p1-5%2bdeb11u7_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/i/icu/libicu67_67.1-7%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/libx/libxml2/libxml2_2.9.10%2bdfsg-6.7%2bdeb11u10_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/liba/libarchive/libarchive13_3.4.3-2%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nghttp2/libnghttp2-14_1.43.0-1%2bdeb11u3_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl4_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc-dev-bin_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/l/linux/linux-libc-dev_5.10.262-1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/glibc/libc6-dev_2.31-13%2bdeb11u14_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/c/curl/libcurl3-gnutls_7.74.0-1.3%2bdeb11u16_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git-man_2.30.2-1%2bdeb11u5_all.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 198.18.0.19 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/ci.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 7 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
