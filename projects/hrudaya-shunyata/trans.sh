D=$1; shift; rm -rf $D; node shoot.mjs --k .25 --s 2 --j 4 --o $D "$@" | grep -v sub; sh sheet.sh $D $D.jpg 12 180
