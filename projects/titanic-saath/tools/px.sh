# renders the first frame of each world and stores it as the picture seen through the previous world's opening
cd "$(dirname "$0")/.."; O=$(mktemp -d); P=${1:-px2}; node shoot.mjs ${2:+--q "$2"} --film-file film.js --raw --k 1 --j 4 --o $O 0.001 9.701 14.401 18.901 23.781 28.401 | grep -vE "sub|404|^done"
cp $O/s_000.00.jpg $P/a.jpg; cp $O/s_009.70.jpg $P/b.jpg; cp $O/s_014.40.jpg $P/c.jpg; cp $O/s_018.90.jpg $P/d.jpg; cp $O/s_023.78.jpg $P/e.jpg; cp $O/s_028.40.jpg $P/f.jpg; ls $P; rm -r $O
