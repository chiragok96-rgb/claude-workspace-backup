# python3 retime.py : audio/lines.json (start, end of each line) + audio/words.json (named words and the second each is spoken) -> film.json.
# Scenes, captions, light, music and effects all use X(line,'word') or T(line,fraction) (film.js, score.py), so a new reading of the same script only needs these two files and this command.
import json
L=[[a,b] for _,a,b in json.load(open('audio/lines.json'))];W=json.load(open('audio/words.json'))
old=json.load(open('film.json'));keep={k:old[k] for k in('soft','ring','even','pre','tone') if k in old and 'X' in old}
json.dump({'dur':round(L[9][1]+1.75,2),'L':L,'X':W,'mute':[],'wide':[round(L[7][1]+.05,2),round(L[9][0]+.12,2)],**keep},open('film.json','w'));print(json.load(open('film.json'))['dur'],json.load(open('film.json'))['wide'])
