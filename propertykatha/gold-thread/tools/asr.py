# asr.py <vo> <model dir> <start-end> ...   Whisper-turbo text for each phrase range (seconds)
import sys,subprocess,numpy as np,sherpa_onnx
M=sys.argv[2].rstrip('/')+'/'
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'turbo-encoder.int8.onnx',decoder=M+'turbo-decoder.int8.onnx',tokens=M+'turbo-tokens.txt',language='hi',task='transcribe',num_threads=2)
for q in sys.argv[3:]:
    a,b=map(float,q.split('-'));s=r.create_stream();s.accept_waveform(16000,np.concatenate([y[int(a*16000):int(b*16000)],np.zeros(16000*16,np.float32)]));r.decode_stream(s);print(q,s.result.text.strip(),flush=True)
