# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：This script will enable the PostgreSQL APT repository on apt.postgresql.org on。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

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
This script will enable the PostgreSQL APT repository on apt.postgresql.org on
your system. The distribution codename used will be bookworm-pgdg.

Using keyring /usr/share/postgresql-common/pgdg/apt.postgresql.org.gpg
Writing /etc/apt/sources.list.d/pgdg.sources ...

Running apt-get update ...
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Get:4 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg InRelease [189 kB]
Get:5 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg/main amd64 Packages [1321 kB]
Fetched 1510 kB in 6s (247 kB/s)
Reading package lists...

You can now start installing packages from apt.postgresql.org.

Have a look at https://wiki.postgresql.org/wiki/Apt for more information;
most notably the FAQ at https://wiki.postgresql.org/wiki/Apt/FAQ
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-client-14 sysstat systemd systemd-timesyncd
Suggested packages:
  default-dbus-session-bus | dbus-session-bus libpq-oauth
  libsasl2-modules-gssapi-mit | libsasl2-modules-gssapi-heimdal
  libsasl2-modules-ldap libsasl2-modules-otp libsasl2-modules-sql lm-sensors
  postgresql-doc-14 isag systemd-container systemd-homed systemd-userdbd
  systemd-boot systemd-resolved libfido2-1 libqrencode4 libtss2-esys-3.0.2-0
  libtss2-mu0 libtss2-rc0 polkitd | policykit-1
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-14-pgvector postgresql-client-14 sysstat systemd
  systemd-timesyncd
0 upgraded, 40 newly installed, 0 to remove and 2 not upgraded.
Need to get 72.6 MB of archives.
After this operation, 297 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.

```

L2 测试收集：

```text
This script will enable the PostgreSQL APT repository on apt.postgresql.org on
your system. The distribution codename used will be bookworm-pgdg.

Using keyring /usr/share/postgresql-common/pgdg/apt.postgresql.org.gpg
Writing /etc/apt/sources.list.d/pgdg.sources ...

Running apt-get update ...
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Get:4 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg InRelease [189 kB]
Get:5 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg/main amd64 Packages [1321 kB]
Fetched 1510 kB in 6s (247 kB/s)
Reading package lists...

You can now start installing packages from apt.postgresql.org.

Have a look at https://wiki.postgresql.org/wiki/Apt for more information;
most notably the FAQ at https://wiki.postgresql.org/wiki/Apt/FAQ
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-client-14 sysstat systemd systemd-timesyncd
Suggested packages:
  default-dbus-session-bus | dbus-session-bus libpq-oauth
  libsasl2-modules-gssapi-mit | libsasl2-modules-gssapi-heimdal
  libsasl2-modules-ldap libsasl2-modules-otp libsasl2-modules-sql lm-sensors
  postgresql-doc-14 isag systemd-container systemd-homed systemd-userdbd
  systemd-boot systemd-resolved libfido2-1 libqrencode4 libtss2-esys-3.0.2-0
  libtss2-mu0 libtss2-rc0 polkitd | policykit-1
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-14-pgvector postgresql-client-14 sysstat systemd
  systemd-timesyncd
0 upgraded, 40 newly installed, 0 to remove and 2 not upgraded.
Need to get 72.6 MB of archives.
After this operation, 297 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.

```

L3 测试执行：

```text
This script will enable the PostgreSQL APT repository on apt.postgresql.org on
your system. The distribution codename used will be bookworm-pgdg.

Using keyring /usr/share/postgresql-common/pgdg/apt.postgresql.org.gpg
Writing /etc/apt/sources.list.d/pgdg.sources ...

Running apt-get update ...
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Get:4 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg InRelease [189 kB]
Get:5 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg/main amd64 Packages [1321 kB]
Fetched 1510 kB in 6s (247 kB/s)
Reading package lists...

You can now start installing packages from apt.postgresql.org.

Have a look at https://wiki.postgresql.org/wiki/Apt for more information;
most notably the FAQ at https://wiki.postgresql.org/wiki/Apt/FAQ
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-client-14 sysstat systemd systemd-timesyncd
Suggested packages:
  default-dbus-session-bus | dbus-session-bus libpq-oauth
  libsasl2-modules-gssapi-mit | libsasl2-modules-gssapi-heimdal
  libsasl2-modules-ldap libsasl2-modules-otp libsasl2-modules-sql lm-sensors
  postgresql-doc-14 isag systemd-container systemd-homed systemd-userdbd
  systemd-boot systemd-resolved libfido2-1 libqrencode4 libtss2-esys-3.0.2-0
  libtss2-mu0 libtss2-rc0 polkitd | policykit-1
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-14-pgvector postgresql-client-14 sysstat systemd
  systemd-timesyncd
0 upgraded, 40 newly installed, 0 to remove and 2 not upgraded.
Need to get 72.6 MB of archives.
After this operation, 297 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.

```


评测阶段：`candidate`

- This script will enable the PostgreSQL APT repository on apt.postgresql.org on
your system. The distribution codename used will be bookworm-pgdg.

Using keyring /usr/share/postgresql-common/pgdg/apt.postgresql.org.gpg
Writing /etc/apt/sources.list.d/pgdg.sources ...

Running apt-get update ...
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Get:4 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg InRelease [189 kB]
Get:5 https://apt.postgresql.org/pub/repos/apt bookworm-pgdg/main amd64 Packages [1321 kB]
Fetched 1510 kB in 6s (247 kB/s)
Reading package lists...

You can now start installing packages from apt.postgresql.org.

Have a look at https://wiki.postgresql.org/wiki/Apt for more information;
most notably the FAQ at https://wiki.postgresql.org/wiki/Apt/FAQ
Reading package lists...
Building dependency tree...
Reading state information...
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-client-14 sysstat systemd systemd-timesyncd
Suggested packages:
  default-dbus-session-bus | dbus-session-bus libpq-oauth
  libsasl2-modules-gssapi-mit | libsasl2-modules-gssapi-heimdal
  libsasl2-modules-ldap libsasl2-modules-otp libsasl2-modules-sql lm-sensors
  postgresql-doc-14 isag systemd-container systemd-homed systemd-userdbd
  systemd-boot systemd-resolved libfido2-1 libqrencode4 libtss2-esys-3.0.2-0
  libtss2-mu0 libtss2-rc0 polkitd | policykit-1
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dmsetup libapparmor1 libargon2-1 libbsd0 libc-l10n libcryptsetup12
  libdbus-1-3 libdevmapper1.02.1 libedit2 libexpat1 libfdisk1 libicu72
  libip4tc2 libjson-c5 libkmod2 libldap-2.5-0 libldap-common libllvm19 libpq5
  libsasl2-2 libsasl2-modules libsasl2-modules-db libsensors-config
  libsensors5 libsystemd-shared libxml2 libxslt1.1 libz3-4 locales
  postgresql-14 postgresql-14-pgvector postgresql-client-14 sysstat systemd
  systemd-timesyncd
0 upgraded, 40 newly installed, 0 to remove and 2 not upgraded.
Need to get 72.6 MB of archives.
After this operation, 297 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/app-tests.yaml:test-package runtime architecture=x64

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 9 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
