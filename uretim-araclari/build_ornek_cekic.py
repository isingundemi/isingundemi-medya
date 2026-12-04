import subprocess
def run(a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
V='scale=1080:1920,setsar=1'
FB='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
segs=[('a','c1.mp4',0.0,3.6,'s1'),('b','c2.mp4',1.0,3.4,'s2'),('c','c3.mp4',0.0,6.9,'s3'),('r','c3.mp4',4.0,0.7,'tr'),('d','c4.mp4',0.0,9.8,'s5')]
parts=[]
for n,src,ss,out,ov in segs:
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)-ss
    ins=['-ss',f'{ss}','-i',src,'-loop','1','-i',f'ov/{ov}.png']
    if n=='r':
        fc=f"[0:v]trim=duration=1.4,reverse,setpts=(PTS-STARTPTS)*0.5,fps=30,{V},boxblur=6:1,eq=saturation=0.5[b];[b][1:v]overlay=0:0[o]"
    else:
        sp=max(1.0,out/dur) if n!='b' else out/min(dur,out)
        fc=f"[0:v]setpts=(PTS-STARTPTS)*{sp:.4f},fps=30,{V}[b];[b][1:v]overlay=0:0[o]"
    lab='o'
    if n=='b':
        fc+=f";[o]drawtext=fontfile={FB}:text='%{{eif\\:min(87\\,87*pow(t/3.3\\,1.6))\\:d}}':fontsize=210:fontcolor=white:borderw=6:bordercolor=black@0.6:x=(w-tw)/2:y=1150,drawtext=fontfile={FB}:text='km/sa':fontsize=64:fontcolor=white:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=1380[o2]"; lab='o2'
    if n=='c':
        fc+=f";[o]crop=1080-40*between(t\\,0\\,0.35):1920-70*between(t\\,0\\,0.35):20*between(t\\,0\\,0.35)+12*sin(t*90)*between(t\\,0\\,0.35):35*between(t\\,0\\,0.35),scale=1080:1920,drawbox=x=0:y=0:w=iw:h=ih:color=white@0.85:t=fill:enable='lt(t\\,0.12)'[o2]"; lab='o2'
    if n=='d':
        ins+=['-loop','1','-i','ov/card.png']; fc+=';[2:v]format=rgba,fade=t=in:st=6.6:d=0.4:alpha=1[c];[o][c]overlay=0:0[o2]'; lab='o2'
    fc+=f';[{lab}]trim=duration={out},format=yuv420p[out]'
    run([*ins,'-filter_complex',fc,'-map','[out]','-t',str(out),'-r','30','-c:v','libx264','-preset','medium','-crf','16','-an',f'p_{n}.mp4'])
    parts.append(f'p_{n}.mp4'); print(n,round(dur,2))
open('list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
run(['-f','concat','-safe','0','-i','list.txt','-c','copy','video_sessiz.mp4'])
