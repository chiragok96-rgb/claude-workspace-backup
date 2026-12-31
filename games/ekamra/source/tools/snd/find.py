import json,csv,re
I={}; 
for s in('dev','eval'):
    m=json.load(open(f'{s}_clips_info_FSD50K.json')); lab={r['fname']:r['labels'] for r in csv.DictReader(open(f'{s}.csv'))}
    for k,v in m.items():
        if 'zero' in v['license'] or 'publicdomain' in v['license']: I[k]=(s,lab.get(k,''),v['title'],' '.join(v['tags'])[:90],v['description'].replace('\n',' ')[:80])
print(len(I)); json.dump(I,open('cc0.json','w'))
Q=dict(moo=r'cow\b|moo\b|cattle',bark=r'\bdog.*bark|bark.*dog',goat=r'\bgoat',india=r'india|temple|bazaar|bazar|market|hindu|street crowd',horn=r'car horn|honk|motorbike horn|bicycle bell|rickshaw',steps=r'footstep.*(dirt|gravel|concrete|sand)|walking on (dirt|gravel|concrete)',punch=r'punch|fight hit',fall=r'body fall|bodyfall|fall.*body',crash=r'car crash|metal crash|crash.*metal',pot=r'(clay|ceramic|pottery|pot|plate).*(break|smash|shatter)',bell=r'temple bell|hand bell|brass bell|church bell single|ghanta',cricket=r'cricket|night.*insect',rain=r'rain.*(heavy|loop|roof)',birds=r'morning birds|dawn|mynah|myna|crow|tropical bird|koel|parrot')
import sys
for q,r in Q.items():
    h=[(k,v) for k,v in I.items() if re.search(r,(v[2]+' '+v[3]+' '+v[4]).lower())]; print('##',q,len(h)); 
    for k,v in h[:int(sys.argv[1]) if len(sys.argv)>1 else 14]: print('  ',k,v[0],'|',v[2][:50],'|',v[1][:50],'|',v[4][:60])
