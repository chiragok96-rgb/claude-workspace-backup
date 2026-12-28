# renders the first frame of each world and stores it as the picture seen through the previous world's opening
cd "$(dirname "$0")/.."; O=$(mktemp -d); node shoot.mjs --film-file film.js --raw --k 1 --j 4 --o $O 0.001 9.701 14.401 18.901 23.781 28.401 | grep -vE "sub|404|^done"
cp $O/s_000.00.jpg px/a.jpg; cp $O/s_009.70.jpg px/b.jpg; cp $O/s_014.40.jpg px/c.jpg; cp $O/s_018.90.jpg px/d.jpg; cp $O/s_023.78.jpg px/e.jpg; cp $O/s_028.40.jpg px/f.jpg; ls px; rm -r $O
