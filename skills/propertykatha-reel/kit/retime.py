# python3 retime.py : film.json from audio/vo.json (start and end of every spoken line). Run after every new voice.
import json;V=json.load(open('audio/vo.json'));L=[[v['from'],v['to']] for v in V];D=round(L[13][1]+2.6,1);json.dump({'dur':D,'dl':0,'L':L,'mute':[],'wide':[round(L[11][0]-.15,2),round(L[12][0]+.25,2)]},open('film.json','w'));print(D,L)
