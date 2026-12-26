# sh film.sh <out dir> <k> <samples> <jobs> [extra flags]   the mixed film: 3D to 19.9 s, both worlds to 22.8 s, paper to the end; then tools/turn.py joins them. Resumes.
O=$1;K=$2;SM=$3;J=$4;shift 4;X="--film --k $K --s $SM --j $J $*";mkdir -p $O/A $O/B
D=$(python3 -c "import json;print(json.load(open('film.json'))['dur'])")
node shoot.mjs $X --mask --nocap --f 3d --from 19.9 --to 22.8 --o $O/A
node shoot.mjs $X --mask --nocap --f paper --from 19.9 --to 22.8 --o $O/B
node shoot.mjs $X --f 3d --from 0 --to 19.9 --o $O/A
node shoot.mjs $X --f paper --from 22.8 --to $D --o $O/B
python3 tools/turn.py $O/A $O/B $O/F 0 $(python3 -c "print(round($D*30))") 19.95 22.75
echo FILM $(ls $O/F | wc -l)
