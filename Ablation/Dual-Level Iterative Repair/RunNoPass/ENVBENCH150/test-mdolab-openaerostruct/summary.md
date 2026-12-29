# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Hit:1 https://deb.debian.org/debian bookworm InRelease。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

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
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
cmake is already the newest version (3.25.1-1).
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config fonts-dejavu-core
  fonts-droid-fallback fonts-liberation2 fonts-lmodern fonts-noto-mono
  fonts-urw-base35 libabsl20220623 libann0 libaom3 libapparmor1
  libauthen-sasl-perl libavahi-client3 libavahi-common-data libavahi-common3
  libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14 libclang1-14
  libclone-perl libcminpack1 libcpptest1 libcups2 libdata-dump-perl libdatrie1
  libdav1d6 libdbus-1-3 libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common
  libdrm-intel1 libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfont-afm-perl libfontconfig1
  libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3 libgl-dev
  libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew2.2 libglib2.0-0
  libglib2.0-data libglu1-mesa libglu1-mesa-dev libglvnd0 libglx-dev
  libglx-mesa0 libglx0 libgraphite2-3 libgs-common libgs10 libgs10-common
  libgts-0.7-5 libgts-bin libgumbo1 libgvc6 libgvpr2 libharfbuzz0b libheif1
  libhtml-form-perl libhtml-format-perl libhtml-parser-perl
  libhtml-tagset-perl libhtml-tree-perl libhttp-cookies-perl
  libhttp-daemon-perl libhttp-date-perl libhttp-message-perl
  libhttp-negotiate-perl libice6 libidn12 libijs-0.35 libio-html-perl
  libio-socket-ssl-perl libio-stringy-perl libipc-system-simple-perl libjbig0
  libjbig2dec0 libjpeg62-turbo libkpathsea6 liblab-gamut1 liblcms2-2 liblerc4
  libllvm14 libllvm15 liblwp-mediatypes-perl liblwp-protocol-https-perl
  libmailtools-perl libminpack1 libmujs2 libnet-dbus-perl libnet-http-perl
  libnet-smtp-ssl-perl libnet-ssleay-perl libopengl-dev libopengl0
  libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0 libpangoft2-1.0-0
  libpaper-utils libpaper1 libpathplan4 libpixman-1-0 libpng16-16 libpotrace0
  libptexenc1 libpthread-stubs0-dev librav1e0 libregexp-ipv6-perl
  libsensors-config libsensors5 libsm6 libsvtav1enc1 libsynctex2 libteckit0
  libtexlua53-5 libtexluajit2 libtext-iconv-perl libthai-data libthai0
  libtie-ixhash-perl libtiff6 libtimedate-perl libtry-tiny-perl liburi-perl
  libwayland-client0 libwayland-server0 libwebp7 libwoff1 libwww-perl
  libwww-robotrules-perl libx11-protocol-perl libx11-xcb1 libx265-199
  libxapian30 libxau-dev libxaw7 libxcb-dri2-0 libxcb-dri3-0 libxcb-glx0
  libxcb-present0 libxcb-randr0 libxcb-render0 libxcb-shape0 libxcb-shm0
  libxcb-sync1 libxcb-xfixes0 libxcb1-dev libxcomposite1 libxcursor1
  libxdmcp-dev libxfixes3 libxft2 libxi6 libxinerama1 libxkbfile1
  libxml-parser-perl libxml-twig-perl libxml-xpathengine-perl libxmu6 libxmuu1
  libxpm4 libxrandr2 libxrender1 libxshmfence1 libxt6 libxtst6 libxv1
  libxxf86dga1 libxxf86vm1 libyuv0 libz3-4 libzzip-0-13 lmodern minpack-dev
  mupdf-tools perl-openssl-defaults poppler-data sensible-utils
  shared-mime-info t1utils tex-common texlive-base texlive-binaries ucf
  x11-common x11-utils x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils
  xfonts-encodings xfonts-utils xorg-sgml-doctools xtrans-dev zutty
Suggested packages:
  default-dbus-session-bus | dbus-session-bus doxygen-latex doxygen-doc
  doxygen-gui fonts-noto fonts-freefont-otf | fonts-freefont-ttf fonts-texgyre
  gsfonts graphviz-doc libdigest-hmac-perl libgssapi-perl libcpptest-doc
  cups-common libeigen3-doc libmpfrc++-dev libcairo2-dev libjpeg-dev
  libpng-dev libxext-dev libxft-dev libxinerama-dev libgd-tools glew-utils
  low-memory-monitor liblcms2-utils libcrypt-ssleay-perl lm-sensors
  libsub-name-perl libbusiness-isbn-perl libauthen-ntlm-perl libx11-doc
  xapian-tools libxcb-doc libunicode-map8-perl libunicode-string-perl
  xml-twig-tools debhelper poppler-utils ghostscript fonts-japanese-mincho
  | fonts-ipafont-mincho fonts-japanese-gothic | fonts-ipafont-gothic
  fonts-arphic-ukai fonts-arphic-uming fonts-nanum gv | postscript-viewer
  perl-tk xpdf | pdf-viewer xzdec texlive-latex-base-doc wp2latex mesa-utils
  nickle cairo-5c xorg-docs-core
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  doxygen dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config
  fonts-dejavu-core fonts-droid-fallback fonts-liberation2 fonts-lmodern
  fonts-noto-mono fonts-urw-base35 graphviz libabsl20220623 libann0 libaom3
  libapparmor1 libauthen-sasl-perl libavahi-client3 libavahi-common-data
  libavahi-common3 libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14
  libclang1-14 libclone-perl libcminpack-dev libcminpack1 libcpptest-dev
  libcpptest1 libcups2 libdata-dump-perl libdatrie1 libdav1d6 libdbus-1-3
  libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common libdrm-intel1
  libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1 libeigen3-dev
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfltk1.3-dev libfont-afm-perl
  libfontconfig1 libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3
  libgl-dev libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew-dev
  libglew2.2 libglib2.0-0 libglib2.0-data libglm-dev libglu1-mesa
  libglu1-mesa-dev libglvnd0 libglx-dev libglx-mesa0 libglx0 libgraphite2-3
  libgs-common libgs10 libgs10-common libgts-0.7-5 libgts-bin libgumbo1
  libgvc6 libgvpr2 libharfbuzz0b libheif1 libhtml-form-perl
  libhtml-format-perl libhtml-parser-perl libhtml-tagset-perl
  libhtml-tree-perl libhttp-cookies-perl libhttp-daemon-perl libhttp-date-perl
  libhttp-message-perl libhttp-negotiate-perl libice6 libidn12 libijs-0.35
  libio-html-perl libio-socket-ssl-perl libio-stringy-perl
  libipc-system-simple-perl libjbig0 libjbig2dec0 libjpeg62-turbo libkpathsea6
  liblab-gamut1 liblcms2-2 liblerc4 libllvm14 libllvm15 liblwp-mediatypes-perl
  liblwp-protocol-https-perl libmailtools-perl libminpack1 libmujs2
  libnet-dbus-perl libnet-http-perl libnet-smtp-ssl-perl libnet-ssleay-perl
  libopengl-dev libopengl0 libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0
  libpangoft2-1.0-0 libpaper-utils libpaper1 libpathplan4 libpixman-1-0
  libpng16-16 libpotrace0 libptexenc1 libpthread-stubs0-dev librav1e0
  libregexp-ipv6-perl libsensors-config libsensors5 libsm6 libsvtav1enc1
  libsynctex2 libteckit0 libtexlua53-5 libtexluajit2 libtext-iconv-perl
  libthai-data libthai0 libtie-ixhash-perl libtiff6 libtimedate-perl
  libtry-tiny-perl liburi-perl libwayland-client0 libwayland-server0 libwebp7
  libwoff1 libwww-perl libwww-robotrules-perl libx11-dev libx11-protocol-perl
  libx11-xcb1 libx265-199 libxapian30 libxau-dev libxaw7 libxcb-dri2-0
  libxcb-dri3-0 libxcb-glx0 libxcb-present0 libxcb-randr0 libxcb-render0
  libxcb-shape0 libxcb-shm0 libxcb-sync1 libxcb-xfixes0 libxcb1-dev
  libxcomposite1 libxcursor1 libxdmcp-dev libxfixes3 libxft2 libxi6
  libxinerama1 libxkbfile1 libxml-parser-perl libxml-twig-perl
  libxml-xpathengine-perl libxmu6 libxmuu1 libxpm4 libxrandr2 libxrender1
  libxshmfence1 libxt6 libxtst6 libxv1 libxxf86dga1 libxxf86vm1 libyuv0
  libz3-4 libzzip-0-13 lmodern minpack-dev mupdf-tools perl-openssl-defaults
  poppler-data sensible-utils shared-mime-info t1utils tex-common texlive-base
  texlive-binaries texlive-latex-base ucf x11-common x11-utils
  x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils xfonts-encodings
  xfonts-utils xorg-sgml-doctools xtrans-dev zutty
0 upgraded, 240 newly installed, 0 to remove and 42 not upgraded.
Need to get 243 MB of archives.
After this operation, 896 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.

```

L2 测试收集：

```text
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
cmake is already the newest version (3.25.1-1).
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config fonts-dejavu-core
  fonts-droid-fallback fonts-liberation2 fonts-lmodern fonts-noto-mono
  fonts-urw-base35 libabsl20220623 libann0 libaom3 libapparmor1
  libauthen-sasl-perl libavahi-client3 libavahi-common-data libavahi-common3
  libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14 libclang1-14
  libclone-perl libcminpack1 libcpptest1 libcups2 libdata-dump-perl libdatrie1
  libdav1d6 libdbus-1-3 libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common
  libdrm-intel1 libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfont-afm-perl libfontconfig1
  libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3 libgl-dev
  libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew2.2 libglib2.0-0
  libglib2.0-data libglu1-mesa libglu1-mesa-dev libglvnd0 libglx-dev
  libglx-mesa0 libglx0 libgraphite2-3 libgs-common libgs10 libgs10-common
  libgts-0.7-5 libgts-bin libgumbo1 libgvc6 libgvpr2 libharfbuzz0b libheif1
  libhtml-form-perl libhtml-format-perl libhtml-parser-perl
  libhtml-tagset-perl libhtml-tree-perl libhttp-cookies-perl
  libhttp-daemon-perl libhttp-date-perl libhttp-message-perl
  libhttp-negotiate-perl libice6 libidn12 libijs-0.35 libio-html-perl
  libio-socket-ssl-perl libio-stringy-perl libipc-system-simple-perl libjbig0
  libjbig2dec0 libjpeg62-turbo libkpathsea6 liblab-gamut1 liblcms2-2 liblerc4
  libllvm14 libllvm15 liblwp-mediatypes-perl liblwp-protocol-https-perl
  libmailtools-perl libminpack1 libmujs2 libnet-dbus-perl libnet-http-perl
  libnet-smtp-ssl-perl libnet-ssleay-perl libopengl-dev libopengl0
  libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0 libpangoft2-1.0-0
  libpaper-utils libpaper1 libpathplan4 libpixman-1-0 libpng16-16 libpotrace0
  libptexenc1 libpthread-stubs0-dev librav1e0 libregexp-ipv6-perl
  libsensors-config libsensors5 libsm6 libsvtav1enc1 libsynctex2 libteckit0
  libtexlua53-5 libtexluajit2 libtext-iconv-perl libthai-data libthai0
  libtie-ixhash-perl libtiff6 libtimedate-perl libtry-tiny-perl liburi-perl
  libwayland-client0 libwayland-server0 libwebp7 libwoff1 libwww-perl
  libwww-robotrules-perl libx11-protocol-perl libx11-xcb1 libx265-199
  libxapian30 libxau-dev libxaw7 libxcb-dri2-0 libxcb-dri3-0 libxcb-glx0
  libxcb-present0 libxcb-randr0 libxcb-render0 libxcb-shape0 libxcb-shm0
  libxcb-sync1 libxcb-xfixes0 libxcb1-dev libxcomposite1 libxcursor1
  libxdmcp-dev libxfixes3 libxft2 libxi6 libxinerama1 libxkbfile1
  libxml-parser-perl libxml-twig-perl libxml-xpathengine-perl libxmu6 libxmuu1
  libxpm4 libxrandr2 libxrender1 libxshmfence1 libxt6 libxtst6 libxv1
  libxxf86dga1 libxxf86vm1 libyuv0 libz3-4 libzzip-0-13 lmodern minpack-dev
  mupdf-tools perl-openssl-defaults poppler-data sensible-utils
  shared-mime-info t1utils tex-common texlive-base texlive-binaries ucf
  x11-common x11-utils x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils
  xfonts-encodings xfonts-utils xorg-sgml-doctools xtrans-dev zutty
Suggested packages:
  default-dbus-session-bus | dbus-session-bus doxygen-latex doxygen-doc
  doxygen-gui fonts-noto fonts-freefont-otf | fonts-freefont-ttf fonts-texgyre
  gsfonts graphviz-doc libdigest-hmac-perl libgssapi-perl libcpptest-doc
  cups-common libeigen3-doc libmpfrc++-dev libcairo2-dev libjpeg-dev
  libpng-dev libxext-dev libxft-dev libxinerama-dev libgd-tools glew-utils
  low-memory-monitor liblcms2-utils libcrypt-ssleay-perl lm-sensors
  libsub-name-perl libbusiness-isbn-perl libauthen-ntlm-perl libx11-doc
  xapian-tools libxcb-doc libunicode-map8-perl libunicode-string-perl
  xml-twig-tools debhelper poppler-utils ghostscript fonts-japanese-mincho
  | fonts-ipafont-mincho fonts-japanese-gothic | fonts-ipafont-gothic
  fonts-arphic-ukai fonts-arphic-uming fonts-nanum gv | postscript-viewer
  perl-tk xpdf | pdf-viewer xzdec texlive-latex-base-doc wp2latex mesa-utils
  nickle cairo-5c xorg-docs-core
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  doxygen dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config
  fonts-dejavu-core fonts-droid-fallback fonts-liberation2 fonts-lmodern
  fonts-noto-mono fonts-urw-base35 graphviz libabsl20220623 libann0 libaom3
  libapparmor1 libauthen-sasl-perl libavahi-client3 libavahi-common-data
  libavahi-common3 libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14
  libclang1-14 libclone-perl libcminpack-dev libcminpack1 libcpptest-dev
  libcpptest1 libcups2 libdata-dump-perl libdatrie1 libdav1d6 libdbus-1-3
  libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common libdrm-intel1
  libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1 libeigen3-dev
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfltk1.3-dev libfont-afm-perl
  libfontconfig1 libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3
  libgl-dev libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew-dev
  libglew2.2 libglib2.0-0 libglib2.0-data libglm-dev libglu1-mesa
  libglu1-mesa-dev libglvnd0 libglx-dev libglx-mesa0 libglx0 libgraphite2-3
  libgs-common libgs10 libgs10-common libgts-0.7-5 libgts-bin libgumbo1
  libgvc6 libgvpr2 libharfbuzz0b libheif1 libhtml-form-perl
  libhtml-format-perl libhtml-parser-perl libhtml-tagset-perl
  libhtml-tree-perl libhttp-cookies-perl libhttp-daemon-perl libhttp-date-perl
  libhttp-message-perl libhttp-negotiate-perl libice6 libidn12 libijs-0.35
  libio-html-perl libio-socket-ssl-perl libio-stringy-perl
  libipc-system-simple-perl libjbig0 libjbig2dec0 libjpeg62-turbo libkpathsea6
  liblab-gamut1 liblcms2-2 liblerc4 libllvm14 libllvm15 liblwp-mediatypes-perl
  liblwp-protocol-https-perl libmailtools-perl libminpack1 libmujs2
  libnet-dbus-perl libnet-http-perl libnet-smtp-ssl-perl libnet-ssleay-perl
  libopengl-dev libopengl0 libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0
  libpangoft2-1.0-0 libpaper-utils libpaper1 libpathplan4 libpixman-1-0
  libpng16-16 libpotrace0 libptexenc1 libpthread-stubs0-dev librav1e0
  libregexp-ipv6-perl libsensors-config libsensors5 libsm6 libsvtav1enc1
  libsynctex2 libteckit0 libtexlua53-5 libtexluajit2 libtext-iconv-perl
  libthai-data libthai0 libtie-ixhash-perl libtiff6 libtimedate-perl
  libtry-tiny-perl liburi-perl libwayland-client0 libwayland-server0 libwebp7
  libwoff1 libwww-perl libwww-robotrules-perl libx11-dev libx11-protocol-perl
  libx11-xcb1 libx265-199 libxapian30 libxau-dev libxaw7 libxcb-dri2-0
  libxcb-dri3-0 libxcb-glx0 libxcb-present0 libxcb-randr0 libxcb-render0
  libxcb-shape0 libxcb-shm0 libxcb-sync1 libxcb-xfixes0 libxcb1-dev
  libxcomposite1 libxcursor1 libxdmcp-dev libxfixes3 libxft2 libxi6
  libxinerama1 libxkbfile1 libxml-parser-perl libxml-twig-perl
  libxml-xpathengine-perl libxmu6 libxmuu1 libxpm4 libxrandr2 libxrender1
  libxshmfence1 libxt6 libxtst6 libxv1 libxxf86dga1 libxxf86vm1 libyuv0
  libz3-4 libzzip-0-13 lmodern minpack-dev mupdf-tools perl-openssl-defaults
  poppler-data sensible-utils shared-mime-info t1utils tex-common texlive-base
  texlive-binaries texlive-latex-base ucf x11-common x11-utils
  x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils xfonts-encodings
  xfonts-utils xorg-sgml-doctools xtrans-dev zutty
0 upgraded, 240 newly installed, 0 to remove and 42 not upgraded.
Need to get 243 MB of archives.
After this operation, 896 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.

```

L3 测试执行：

```text
Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
cmake is already the newest version (3.25.1-1).
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config fonts-dejavu-core
  fonts-droid-fallback fonts-liberation2 fonts-lmodern fonts-noto-mono
  fonts-urw-base35 libabsl20220623 libann0 libaom3 libapparmor1
  libauthen-sasl-perl libavahi-client3 libavahi-common-data libavahi-common3
  libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14 libclang1-14
  libclone-perl libcminpack1 libcpptest1 libcups2 libdata-dump-perl libdatrie1
  libdav1d6 libdbus-1-3 libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common
  libdrm-intel1 libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfont-afm-perl libfontconfig1
  libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3 libgl-dev
  libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew2.2 libglib2.0-0
  libglib2.0-data libglu1-mesa libglu1-mesa-dev libglvnd0 libglx-dev
  libglx-mesa0 libglx0 libgraphite2-3 libgs-common libgs10 libgs10-common
  libgts-0.7-5 libgts-bin libgumbo1 libgvc6 libgvpr2 libharfbuzz0b libheif1
  libhtml-form-perl libhtml-format-perl libhtml-parser-perl
  libhtml-tagset-perl libhtml-tree-perl libhttp-cookies-perl
  libhttp-daemon-perl libhttp-date-perl libhttp-message-perl
  libhttp-negotiate-perl libice6 libidn12 libijs-0.35 libio-html-perl
  libio-socket-ssl-perl libio-stringy-perl libipc-system-simple-perl libjbig0
  libjbig2dec0 libjpeg62-turbo libkpathsea6 liblab-gamut1 liblcms2-2 liblerc4
  libllvm14 libllvm15 liblwp-mediatypes-perl liblwp-protocol-https-perl
  libmailtools-perl libminpack1 libmujs2 libnet-dbus-perl libnet-http-perl
  libnet-smtp-ssl-perl libnet-ssleay-perl libopengl-dev libopengl0
  libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0 libpangoft2-1.0-0
  libpaper-utils libpaper1 libpathplan4 libpixman-1-0 libpng16-16 libpotrace0
  libptexenc1 libpthread-stubs0-dev librav1e0 libregexp-ipv6-perl
  libsensors-config libsensors5 libsm6 libsvtav1enc1 libsynctex2 libteckit0
  libtexlua53-5 libtexluajit2 libtext-iconv-perl libthai-data libthai0
  libtie-ixhash-perl libtiff6 libtimedate-perl libtry-tiny-perl liburi-perl
  libwayland-client0 libwayland-server0 libwebp7 libwoff1 libwww-perl
  libwww-robotrules-perl libx11-protocol-perl libx11-xcb1 libx265-199
  libxapian30 libxau-dev libxaw7 libxcb-dri2-0 libxcb-dri3-0 libxcb-glx0
  libxcb-present0 libxcb-randr0 libxcb-render0 libxcb-shape0 libxcb-shm0
  libxcb-sync1 libxcb-xfixes0 libxcb1-dev libxcomposite1 libxcursor1
  libxdmcp-dev libxfixes3 libxft2 libxi6 libxinerama1 libxkbfile1
  libxml-parser-perl libxml-twig-perl libxml-xpathengine-perl libxmu6 libxmuu1
  libxpm4 libxrandr2 libxrender1 libxshmfence1 libxt6 libxtst6 libxv1
  libxxf86dga1 libxxf86vm1 libyuv0 libz3-4 libzzip-0-13 lmodern minpack-dev
  mupdf-tools perl-openssl-defaults poppler-data sensible-utils
  shared-mime-info t1utils tex-common texlive-base texlive-binaries ucf
  x11-common x11-utils x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils
  xfonts-encodings xfonts-utils xorg-sgml-doctools xtrans-dev zutty
Suggested packages:
  default-dbus-session-bus | dbus-session-bus doxygen-latex doxygen-doc
  doxygen-gui fonts-noto fonts-freefont-otf | fonts-freefont-ttf fonts-texgyre
  gsfonts graphviz-doc libdigest-hmac-perl libgssapi-perl libcpptest-doc
  cups-common libeigen3-doc libmpfrc++-dev libcairo2-dev libjpeg-dev
  libpng-dev libxext-dev libxft-dev libxinerama-dev libgd-tools glew-utils
  low-memory-monitor liblcms2-utils libcrypt-ssleay-perl lm-sensors
  libsub-name-perl libbusiness-isbn-perl libauthen-ntlm-perl libx11-doc
  xapian-tools libxcb-doc libunicode-map8-perl libunicode-string-perl
  xml-twig-tools debhelper poppler-utils ghostscript fonts-japanese-mincho
  | fonts-ipafont-mincho fonts-japanese-gothic | fonts-ipafont-gothic
  fonts-arphic-ukai fonts-arphic-uming fonts-nanum gv | postscript-viewer
  perl-tk xpdf | pdf-viewer xzdec texlive-latex-base-doc wp2latex mesa-utils
  nickle cairo-5c xorg-docs-core
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  doxygen dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config
  fonts-dejavu-core fonts-droid-fallback fonts-liberation2 fonts-lmodern
  fonts-noto-mono fonts-urw-base35 graphviz libabsl20220623 libann0 libaom3
  libapparmor1 libauthen-sasl-perl libavahi-client3 libavahi-common-data
  libavahi-common3 libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14
  libclang1-14 libclone-perl libcminpack-dev libcminpack1 libcpptest-dev
  libcpptest1 libcups2 libdata-dump-perl libdatrie1 libdav1d6 libdbus-1-3
  libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common libdrm-intel1
  libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1 libeigen3-dev
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfltk1.3-dev libfont-afm-perl
  libfontconfig1 libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3
  libgl-dev libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew-dev
  libglew2.2 libglib2.0-0 libglib2.0-data libglm-dev libglu1-mesa
  libglu1-mesa-dev libglvnd0 libglx-dev libglx-mesa0 libglx0 libgraphite2-3
  libgs-common libgs10 libgs10-common libgts-0.7-5 libgts-bin libgumbo1
  libgvc6 libgvpr2 libharfbuzz0b libheif1 libhtml-form-perl
  libhtml-format-perl libhtml-parser-perl libhtml-tagset-perl
  libhtml-tree-perl libhttp-cookies-perl libhttp-daemon-perl libhttp-date-perl
  libhttp-message-perl libhttp-negotiate-perl libice6 libidn12 libijs-0.35
  libio-html-perl libio-socket-ssl-perl libio-stringy-perl
  libipc-system-simple-perl libjbig0 libjbig2dec0 libjpeg62-turbo libkpathsea6
  liblab-gamut1 liblcms2-2 liblerc4 libllvm14 libllvm15 liblwp-mediatypes-perl
  liblwp-protocol-https-perl libmailtools-perl libminpack1 libmujs2
  libnet-dbus-perl libnet-http-perl libnet-smtp-ssl-perl libnet-ssleay-perl
  libopengl-dev libopengl0 libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0
  libpangoft2-1.0-0 libpaper-utils libpaper1 libpathplan4 libpixman-1-0
  libpng16-16 libpotrace0 libptexenc1 libpthread-stubs0-dev librav1e0
  libregexp-ipv6-perl libsensors-config libsensors5 libsm6 libsvtav1enc1
  libsynctex2 libteckit0 libtexlua53-5 libtexluajit2 libtext-iconv-perl
  libthai-data libthai0 libtie-ixhash-perl libtiff6 libtimedate-perl
  libtry-tiny-perl liburi-perl libwayland-client0 libwayland-server0 libwebp7
  libwoff1 libwww-perl libwww-robotrules-perl libx11-dev libx11-protocol-perl
  libx11-xcb1 libx265-199 libxapian30 libxau-dev libxaw7 libxcb-dri2-0
  libxcb-dri3-0 libxcb-glx0 libxcb-present0 libxcb-randr0 libxcb-render0
  libxcb-shape0 libxcb-shm0 libxcb-sync1 libxcb-xfixes0 libxcb1-dev
  libxcomposite1 libxcursor1 libxdmcp-dev libxfixes3 libxft2 libxi6
  libxinerama1 libxkbfile1 libxml-parser-perl libxml-twig-perl
  libxml-xpathengine-perl libxmu6 libxmuu1 libxpm4 libxrandr2 libxrender1
  libxshmfence1 libxt6 libxtst6 libxv1 libxxf86dga1 libxxf86vm1 libyuv0
  libz3-4 libzzip-0-13 lmodern minpack-dev mupdf-tools perl-openssl-defaults
  poppler-data sensible-utils shared-mime-info t1utils tex-common texlive-base
  texlive-binaries texlive-latex-base ucf x11-common x11-utils
  x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils xfonts-encodings
  xfonts-utils xorg-sgml-doctools xtrans-dev zutty
0 upgraded, 240 newly installed, 0 to remove and 42 not upgraded.
Need to get 243 MB of archives.
After this operation, 896 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.

```


评测阶段：`candidate`

- Hit:1 https://deb.debian.org/debian bookworm InRelease
Hit:2 https://deb.debian.org/debian bookworm-updates InRelease
Hit:3 https://deb.debian.org/debian-security bookworm-security InRelease
Reading package lists...
Reading package lists...
Building dependency tree...
Reading state information...
cmake is already the newest version (3.25.1-1).
The following additional packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config fonts-dejavu-core
  fonts-droid-fallback fonts-liberation2 fonts-lmodern fonts-noto-mono
  fonts-urw-base35 libabsl20220623 libann0 libaom3 libapparmor1
  libauthen-sasl-perl libavahi-client3 libavahi-common-data libavahi-common3
  libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14 libclang1-14
  libclone-perl libcminpack1 libcpptest1 libcups2 libdata-dump-perl libdatrie1
  libdav1d6 libdbus-1-3 libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common
  libdrm-intel1 libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfont-afm-perl libfontconfig1
  libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3 libgl-dev
  libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew2.2 libglib2.0-0
  libglib2.0-data libglu1-mesa libglu1-mesa-dev libglvnd0 libglx-dev
  libglx-mesa0 libglx0 libgraphite2-3 libgs-common libgs10 libgs10-common
  libgts-0.7-5 libgts-bin libgumbo1 libgvc6 libgvpr2 libharfbuzz0b libheif1
  libhtml-form-perl libhtml-format-perl libhtml-parser-perl
  libhtml-tagset-perl libhtml-tree-perl libhttp-cookies-perl
  libhttp-daemon-perl libhttp-date-perl libhttp-message-perl
  libhttp-negotiate-perl libice6 libidn12 libijs-0.35 libio-html-perl
  libio-socket-ssl-perl libio-stringy-perl libipc-system-simple-perl libjbig0
  libjbig2dec0 libjpeg62-turbo libkpathsea6 liblab-gamut1 liblcms2-2 liblerc4
  libllvm14 libllvm15 liblwp-mediatypes-perl liblwp-protocol-https-perl
  libmailtools-perl libminpack1 libmujs2 libnet-dbus-perl libnet-http-perl
  libnet-smtp-ssl-perl libnet-ssleay-perl libopengl-dev libopengl0
  libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0 libpangoft2-1.0-0
  libpaper-utils libpaper1 libpathplan4 libpixman-1-0 libpng16-16 libpotrace0
  libptexenc1 libpthread-stubs0-dev librav1e0 libregexp-ipv6-perl
  libsensors-config libsensors5 libsm6 libsvtav1enc1 libsynctex2 libteckit0
  libtexlua53-5 libtexluajit2 libtext-iconv-perl libthai-data libthai0
  libtie-ixhash-perl libtiff6 libtimedate-perl libtry-tiny-perl liburi-perl
  libwayland-client0 libwayland-server0 libwebp7 libwoff1 libwww-perl
  libwww-robotrules-perl libx11-protocol-perl libx11-xcb1 libx265-199
  libxapian30 libxau-dev libxaw7 libxcb-dri2-0 libxcb-dri3-0 libxcb-glx0
  libxcb-present0 libxcb-randr0 libxcb-render0 libxcb-shape0 libxcb-shm0
  libxcb-sync1 libxcb-xfixes0 libxcb1-dev libxcomposite1 libxcursor1
  libxdmcp-dev libxfixes3 libxft2 libxi6 libxinerama1 libxkbfile1
  libxml-parser-perl libxml-twig-perl libxml-xpathengine-perl libxmu6 libxmuu1
  libxpm4 libxrandr2 libxrender1 libxshmfence1 libxt6 libxtst6 libxv1
  libxxf86dga1 libxxf86vm1 libyuv0 libz3-4 libzzip-0-13 lmodern minpack-dev
  mupdf-tools perl-openssl-defaults poppler-data sensible-utils
  shared-mime-info t1utils tex-common texlive-base texlive-binaries ucf
  x11-common x11-utils x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils
  xfonts-encodings xfonts-utils xorg-sgml-doctools xtrans-dev zutty
Suggested packages:
  default-dbus-session-bus | dbus-session-bus doxygen-latex doxygen-doc
  doxygen-gui fonts-noto fonts-freefont-otf | fonts-freefont-ttf fonts-texgyre
  gsfonts graphviz-doc libdigest-hmac-perl libgssapi-perl libcpptest-doc
  cups-common libeigen3-doc libmpfrc++-dev libcairo2-dev libjpeg-dev
  libpng-dev libxext-dev libxft-dev libxinerama-dev libgd-tools glew-utils
  low-memory-monitor liblcms2-utils libcrypt-ssleay-perl lm-sensors
  libsub-name-perl libbusiness-isbn-perl libauthen-ntlm-perl libx11-doc
  xapian-tools libxcb-doc libunicode-map8-perl libunicode-string-perl
  xml-twig-tools debhelper poppler-utils ghostscript fonts-japanese-mincho
  | fonts-ipafont-mincho fonts-japanese-gothic | fonts-ipafont-gothic
  fonts-arphic-ukai fonts-arphic-uming fonts-nanum gv | postscript-viewer
  perl-tk xpdf | pdf-viewer xzdec texlive-latex-base-doc wp2latex mesa-utils
  nickle cairo-5c xorg-docs-core
The following NEW packages will be installed:
  dbus dbus-bin dbus-daemon dbus-session-bus-common dbus-system-bus-common
  doxygen dvisvgm fltk1.3-doc fluid fontconfig fontconfig-config
  fonts-dejavu-core fonts-droid-fallback fonts-liberation2 fonts-lmodern
  fonts-noto-mono fonts-urw-base35 graphviz libabsl20220623 libann0 libaom3
  libapparmor1 libauthen-sasl-perl libavahi-client3 libavahi-common-data
  libavahi-common3 libavif15 libcairo2 libcdt5 libcgraph6 libclang-cpp14
  libclang1-14 libclone-perl libcminpack-dev libcminpack1 libcpptest-dev
  libcpptest1 libcups2 libdata-dump-perl libdatrie1 libdav1d6 libdbus-1-3
  libde265-0 libdeflate0 libdrm-amdgpu1 libdrm-common libdrm-intel1
  libdrm-nouveau2 libdrm-radeon1 libdrm2 libegl-mesa0 libegl1 libeigen3-dev
  libelf1 libencode-locale-perl libfile-basedir-perl libfile-desktopentry-perl
  libfile-listing-perl libfile-mimeinfo-perl libfltk-cairo1.3 libfltk-forms1.3
  libfltk-gl1.3 libfltk-images1.3 libfltk1.3 libfltk1.3-dev libfont-afm-perl
  libfontconfig1 libfontenc1 libfreetype6 libfribidi0 libgav1-1 libgbm1 libgd3
  libgl-dev libgl1 libgl1-mesa-dri libglapi-mesa libgles2 libglew-dev
  libglew2.2 libglib2.0-0 libglib2.0-data libglm-dev libglu1-mesa
  libglu1-mesa-dev libglvnd0 libglx-dev libglx-mesa0 libglx0 libgraphite2-3
  libgs-common libgs10 libgs10-common libgts-0.7-5 libgts-bin libgumbo1
  libgvc6 libgvpr2 libharfbuzz0b libheif1 libhtml-form-perl
  libhtml-format-perl libhtml-parser-perl libhtml-tagset-perl
  libhtml-tree-perl libhttp-cookies-perl libhttp-daemon-perl libhttp-date-perl
  libhttp-message-perl libhttp-negotiate-perl libice6 libidn12 libijs-0.35
  libio-html-perl libio-socket-ssl-perl libio-stringy-perl
  libipc-system-simple-perl libjbig0 libjbig2dec0 libjpeg62-turbo libkpathsea6
  liblab-gamut1 liblcms2-2 liblerc4 libllvm14 libllvm15 liblwp-mediatypes-perl
  liblwp-protocol-https-perl libmailtools-perl libminpack1 libmujs2
  libnet-dbus-perl libnet-http-perl libnet-smtp-ssl-perl libnet-ssleay-perl
  libopengl-dev libopengl0 libopenjp2-7 libpango-1.0-0 libpangocairo-1.0-0
  libpangoft2-1.0-0 libpaper-utils libpaper1 libpathplan4 libpixman-1-0
  libpng16-16 libpotrace0 libptexenc1 libpthread-stubs0-dev librav1e0
  libregexp-ipv6-perl libsensors-config libsensors5 libsm6 libsvtav1enc1
  libsynctex2 libteckit0 libtexlua53-5 libtexluajit2 libtext-iconv-perl
  libthai-data libthai0 libtie-ixhash-perl libtiff6 libtimedate-perl
  libtry-tiny-perl liburi-perl libwayland-client0 libwayland-server0 libwebp7
  libwoff1 libwww-perl libwww-robotrules-perl libx11-dev libx11-protocol-perl
  libx11-xcb1 libx265-199 libxapian30 libxau-dev libxaw7 libxcb-dri2-0
  libxcb-dri3-0 libxcb-glx0 libxcb-present0 libxcb-randr0 libxcb-render0
  libxcb-shape0 libxcb-shm0 libxcb-sync1 libxcb-xfixes0 libxcb1-dev
  libxcomposite1 libxcursor1 libxdmcp-dev libxfixes3 libxft2 libxi6
  libxinerama1 libxkbfile1 libxml-parser-perl libxml-twig-perl
  libxml-xpathengine-perl libxmu6 libxmuu1 libxpm4 libxrandr2 libxrender1
  libxshmfence1 libxt6 libxtst6 libxv1 libxxf86dga1 libxxf86vm1 libyuv0
  libz3-4 libzzip-0-13 lmodern minpack-dev mupdf-tools perl-openssl-defaults
  poppler-data sensible-utils shared-mime-info t1utils tex-common texlive-base
  texlive-binaries texlive-latex-base ucf x11-common x11-utils
  x11-xserver-utils x11proto-dev xdg-user-dirs xdg-utils xfonts-encodings
  xfonts-utils xorg-sgml-doctools xtrans-dev zutty
0 upgraded, 240 newly installed, 0 to remove and 42 not upgraded.
Need to get 243 MB of archives.
After this operation, 896 MB of additional disk space will be used.
Do you want to continue? [Y/n] Abort.


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/oas.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 10 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
