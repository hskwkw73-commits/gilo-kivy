[app]
android.accept_sdk_license = True
title = GILO VIP
package.name = gilovip
package.domain = com.gilo
version = 1.0.0

source.dir = .
source.include_exts = py,png,jpg,kv,ttf,json
source.exclude_dirs = .git,.github,bin,.buildozer

requirements = python3==3.11.10,hostpython3==3.11.10,kivy==2.3.0,requests,pyjnius,urllib3,certifi,charset-normalizer,idna,openssl

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a

android.permissions = INTERNET,ACCESS_NETWORK_STATE

icon.filename = %(source.dir)s/assets/saturn2.png

[buildozer]
log_level = 2
warn_on_root = 0
p4a.splashscreen = None
android.loading_label = ""
android.use_custom_launcher = True
