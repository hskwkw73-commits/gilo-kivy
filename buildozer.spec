[app]
title = GILO VIP
package.name = gilovip
package.domain = com.gilo
version = 1.0.0

source.dir = .
source.include_exts = py,png,jpg,kv,ttf,json
source.exclude_dirs = .git,.github,bin,.buildozer

requirements = python3,kivy,requests,pyjnius,urllib3,chardet,idna,certifi

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a

android.permissions = INTERNET,ACCESS_NETWORK_STATE

icon.filename = %(source.dir)s/assets/pubg_icon.png

[buildozer]
log_level = 2
warn_on_root = 1
