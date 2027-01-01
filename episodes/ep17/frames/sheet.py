import subprocess, sys
from PIL import Image, ImageDraw
def sheet(src, fps, out, cols):
    import glob, os
    os.makedirs('/tmp/sh', exist_ok=True)
    for f in glob.glob('/tmp/sh/*.jpg'): os.remove(f)
    subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-i',src,'-vf',f'fps={fps},scale=180:320','/tmp/sh/f_%03d.jpg'],check=True)
    fs=sorted(glob.glob('/tmp/sh/f_*.jpg'))
    rows=(len(fs)+cols-1)//cols
    S=Image.new('RGB',(cols*180,rows*320),'black'); d=ImageDraw.Draw(S)
    for k,f in enumerate(fs):
        im=Image.open(f); x=(k%cols)*180; y=(k//cols)*320; S.paste(im,(x,y))
        d.rectangle([x,y,x+46,y+16],fill='black'); d.text((x+3,y+2),f"{k/fps:.1f}s",fill='yellow')
    S.save(out)
sheet(sys.argv[1], float(sys.argv[2]), sys.argv[3], int(sys.argv[4]))
