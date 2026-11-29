[app]
title = Baby Tom and Angela
package.name = babytomangela
package.domain = org.zohaibbaloch
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,mp3,wav,ogg,txt
version = 0.1
requirements = python3,kivy,cython==0.29.36

orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.private_storage = True
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1

android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
