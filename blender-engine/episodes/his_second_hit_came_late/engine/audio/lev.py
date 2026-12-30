import wave,numpy as np,sys
y=np.frombuffer(wave.open('mix.wav').readframes(-1),'<i2').reshape(-1,2).mean(1)/32768.;n=2400
print(' '.join(f"{i*n/48000:.2f}:{20*np.log10(np.sqrt((y[i*n:i*n+n]**2).mean())+1e-9):.0f}" for i in range(int(8.4*48000/n))))
