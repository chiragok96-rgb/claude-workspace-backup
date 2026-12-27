D=$1;shift; rm -rf $D; node shoot.mjs --k .4 --s 3 --j 4 --o $D "$@" | grep -v 'sub'
