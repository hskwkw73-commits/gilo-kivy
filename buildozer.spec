[app]

title = GILO VIP
package.name = gilovip
package.domain = org.gilovip

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,otf,json

version = 1.0

requirements = python3==3.11.10,hostpython3==3.11.10,kivy==2.3.0,openssl,pyjnius,requests,urllib3,chardet,idna,certifi

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE

android.api = 34
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.buildtools = 34.0.0
android.accept_sdk_license = True

android.archs = arm64-v8a

android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1

