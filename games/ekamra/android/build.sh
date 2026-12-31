#!/bin/sh
# Builds the Android app from the web folder.  Needs Ubuntu packages: aapt zipalign apksigner dalvik-exchange libandroid-23-java and a JDK.
# usage: sh build.sh <work dir> <key store> <out.apk>   (a key store is made if it does not exist; password from EKAMRA_KEY)
set -e
H=$(cd "$(dirname "$0")" && pwd); W=$1; K=$2; O=$3; J=/usr/lib/android-sdk/platforms/android-23/android.jar; P=${EKAMRA_KEY:?set EKAMRA_KEY}
rm -rf "$W/b"; mkdir -p "$W/b/gen" "$W/b/cls" "$W/b/assets"; cp -r "$H/../web" "$W/b/assets/web"; rm -f "$W/b/assets/web/view.html" "$W/b/assets/web/play.html"
aapt package -f -m -J "$W/b/gen" -M "$H/AndroidManifest.xml" -S "$H/res" -I $J
javac -nowarn --release 8 -cp $J -d "$W/b/cls" $(find "$H/src" "$W/b/gen" -name '*.java') 2>&1 | grep -v "warning\|JAVA_TOOL\|Note" || true
dalvik-exchange --dex --min-sdk-version=26 --output="$W/b/classes.dex" "$W/b/cls"
aapt package -f -M "$H/AndroidManifest.xml" -S "$H/res" -A "$W/b/assets" -I $J -0 arsc -0 mp3 -0 webp -0 woff2 -F "$W/b/u.apk"
(cd "$W/b" && aapt add u.apk classes.dex >/dev/null); zipalign -f 4 "$W/b/u.apk" "$W/b/a.apk"
[ -f "$K" ] || keytool -genkeypair -keystore "$K" -storepass "$P" -keypass "$P" -alias game -keyalg RSA -keysize 2048 -validity 10950 -dname "CN=Ekamra" >/dev/null 2>&1
apksigner sign --ks "$K" --ks-pass "pass:$P" --key-pass "pass:$P" --v1-signing-enabled true --v2-signing-enabled true --out "$O" "$W/b/a.apk"; apksigner verify --print-certs "$O" >/dev/null && ls -la "$O"
