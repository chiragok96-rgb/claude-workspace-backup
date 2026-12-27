import sherpa_onnx as S,numpy as np,subprocess,soundfile as sf
r=subprocess.run(['ffmpeg','-v','error','-i','../song/song.mp3','-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(r,np.float32).reshape(-1,2).T.copy()
c=S.OfflineSourceSeparationConfig(model=S.OfflineSourceSeparationModelConfig(uvr=S.OfflineSourceSeparationUvrModelConfig(model='voc.onnx'),num_threads=4))
o=S.OfflineSourceSeparation(c).process(sample_rate=44100,samples=x)
print(len(o.stems),o.sample_rate)
for i,s in enumerate(o.stems): d=np.array(s.data);print(i,d.shape,np.sqrt((d**2).mean()));sf.write(f'stem{i}.wav',d.T,o.sample_rate)
