import os,sys,struct,select,mmap,queue,threading,time,zipfile,traceback
from pathlib import Path
from PIL import Image,ImageDraw
import demo,screen
def fb(k):return Path('/sys/class/graphics/fb0',k).read_text().strip()
width,height=map(int,fb('virtual_size').split(','))
stride=int(fb('stride'));bits=int(fb('bits_per_pixel'))
with open('/dev/fb0','r+b',buffering=0) as f:mem=mmap.mmap(f.fileno(),stride*height)
inputs=[os.open(p,os.O_RDONLY|os.O_NONBLOCK) for p in Path('/dev/input').glob('event*')]
cursor=Image.new('RGBA',(20,28),(0,0,0,0))
ImageDraw.Draw(cursor).polygon([(0,0),(0,23),(5,18),(10,27),(15,24),(10,16),(19,16)],fill='white',outline='black',width=2)
def paint(img,x=0,y=0):
    if bits==16:
        import array
        v=array.array('I',img.tobytes('raw','BGRX'))
        buf=array.array('H',(((p>>8)&0xf800)|((p>>5)&0x7e0)|((p>>3)&31) for p in v)).tobytes()
    else:buf=img.tobytes('raw','BGRX' if bits==32 else 'BGR')
    n=img.width*(bits//8)
    if not x and stride==n:mem[y*stride:y*stride+len(buf)]=buf;return
    for j in range(img.height):
        k=(y+j)*stride+x*(bits//8)
        mem[k:k+n]=buf[j*n:(j+1)*n]
def mouse(x,y,show=True):
    img=base.crop((x,y,min(x+20,width),min(y+28,height)))
    if show:img.paste(cursor,(0,0),cursor)
    paint(img,x,y)
def run(n):
    try:
        events.put(('result',demo.run(n,lambda stage:events.put(('stage',stage)))))
    except Exception as e:
        traceback.print_exc();events.put(('error',str(e)))
n=12;mode=prev='home';stage=0;error='';data=None;events=queue.SimpleQueue()
mx,my=width-39,height-37
def render():
    global base,buttons
    base,buttons=screen.draw(n,mode,data,stage,error)
    if base.size!=(width,height):base=base.resize((width,height))
    paint(base);mouse(mx,my)
    print('UI',mode,n,stage,flush=True)
def action(a):
    global n,mode,prev,data,stage,error,focus
    if mode=="busy":return
    if a=='back':mode=prev
    elif a=='power' and mode=='exit':sys.exit(0)
    elif a=='quit':prev=mode;mode='exit'
    elif a in ('11','12') and mode=='home':n=int(a)
    elif a=='inspect':
        try:
            with zipfile.ZipFile(demo.checked(n)) as z:data=z.read(f'gdn-standalone-0.4.5rc{n}/review_demo/source/batching.py').decode().splitlines()
            mode='inspect'
        except Exception as e:mode='error';error=str(e)
    elif a=='run' and mode in ['home','inspect']:
        mode='busy';stage=0;data=None;render();threading.Thread(target=run,args=(n,),daemon=True).start();return
    elif a in ('result','hashes','evidence','home'):mode=a
    else:return
    render()
def key(v):
    if mode=="busy":return
    if v==16:action('power' if mode=='exit' else 'quit');return
    if v==1:action(dict(error='home',exit='back',inspect='home',result='home',evidence='result',hashes='evidence').get(mode));return
    if mode=='home' and v in (105,106,15):action(str(23-n));return
    if mode=='home' and v in (2,3):action('12' if v==2 else '11');return
    if v==23 and mode=='home':action('inspect');return
    if v in (28,96,57):action(dict(home='run',inspect='run',result='evidence',evidence='hashes',hashes='evidence',exit='back').get(mode))
render()
while True:
    while not events.empty():
        kind,val=events.get()
        if kind=='stage':
            if val==stage:continue
            stage=val
        elif kind=='error':mode='error';error=val
        else:data=val;mode='result'
        render()
    for fd in select.select(inputs,[],[],.20 if mode=='busy' else 1)[0]:
        bx,by=mx,my
        for sec,us,typ,code,value in struct.iter_unpack('llHHi',os.read(fd,24*128)):
            if typ==2:
                if code==0:mx=max(0,min(width-1,mx+value))
                if code==1:my=max(0,min(height-1,my+value))
            if typ==1 and value==1:
                if code==272:
                    for x,y,X,Y,act in buttons:
                        if x<=mx*1024/width<=X and y<=my*768/height<=Y:action(act);break
                else:key(code)
        if (bx,by)!=(mx,my):mouse(bx,by,False);mouse(mx,my)
