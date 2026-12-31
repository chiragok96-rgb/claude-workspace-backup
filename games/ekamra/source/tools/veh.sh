# veh.sh [names...] : rebuild vehicles and pack
S=/tmp/ekamra; P=/home/user/claude-workspace-backup/games/ekamra/pipeline/models; W=/home/user/claude-workspace-backup/games/ekamra/web/assets; N="auto pulsar scooty vespa bullet amby sedan hatch mini pickup tata bus cycle rick cart swift suv"
cd $S/tools; (for g in ${@:-"auto pulsar scooty vespa" "hatch mini pickup tata amby sedan" "bus cycle rick cart bullet"}; do :; done)
rm -f ../veh/part_*.v8 ../veh/part_*.json; for g in "auto pulsar scooty hatch" "vespa mini pickup tata" "bus cycle rick suv" "amby sedan cart bullet swift"; do (node $P/vehicles.mjs ../assets/objv/glb ../veh x $g 2>&1 | cut -c1-200) & done; wait
node $P/merge.mjs ../veh $W/vehicles.bin $N
