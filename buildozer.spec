[app]

# اسم التطبيق والمعرّف
title = GILO VIP
package.name = gilovip
package.domain = org.gilovip

# مجلد الكود والملفات المسموح بتضمينها (شامل الخط cof.ttf والصور والواجهات)
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,otf,json

# الإصدار
version = 1.0

# المكتبات المطلوبة لتطبيقك
requirements = python3==3.11.10,hostpython3==3.11.10,kivy==2.3.0,openssl,pyjnius,requests,urllib3,chardet,idna,certifi

# اتجاه الشاشة وملء الشاشة
orientation = portrait
fullscreen = 0

# (اختياري) إذا كان لديك ملف أيقونة أو شاشة بداية، احذف علامة # وضع الاسم الصحيح
# icon.filename = %(source.dir)s/icon.png
# presplash.filename = %(source.dir)s/presplash.png

# صلاحيات أندرويد (للإنترنت والتحديث)
android.permissions = INTERNET,ACCESS_NETWORK_STATE

# إعدادات أدوات البناء المستقرة (بدل النسخة التجريبية rc2)
android.api = 34
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.buildtools = 34.0.0
android.accept_sdk_license = True

# مؤقتاً لمعالج واحد لتسريع أول بناء ناجح وتجنب timeout
# بعد نجاح البناء، غيّرها إلى: arm64-v8a, armeabi-v7a
android.archs = arm64-v8a

android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
