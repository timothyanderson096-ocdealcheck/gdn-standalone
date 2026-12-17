"""OC Labs GDN, a fixed-size offline graphical console. No window server required."""
from PIL import Image,ImageFont,ImageDraw
import functools,math,textwrap
from demo import DIGEST
bg='#081623';panel='#102636';ink='#F4FAFC';gray='#b4cbd6';muted='#93afbf';mint='#62efc5';blue='#85caff';amber='#ffc479';edge='#264254';dark='#06252c'
@functools.lru_cache(maxsize=40)
def font(px,kind):
    return ImageFont.truetype('/app/DejaVuSans'+{'b':'-Bold','m':'Mono','r':''}[kind]+'.ttf',px,layout_engine=ImageFont.Layout.BASIC)
def rect(box,fill=panel,border=None,r=14):
    g.rounded_rectangle(box,r,fill,outline=border,width=1)
def text(x,y,s,sz=18,col=ink,style='r',anchor='lm'):
    g.text((x,y),s,font=font(sz,style),fill=col,anchor=anchor)
def dot(x,y,color,r=5):
    g.ellipse((x-r,y-r,x+r,y+r),fill=color)
def line(coords,col=edge,w=1):
    g.line(coords,fill=col,width=w,joint='curve')
def label(x,y,s,col=muted):text(x,y,s,14,col,'b')
def btn(x,y,w,h,s,act,active=False,primary=False):
    buttons.append((x,y,x+w,y+h,act))
    rect((x,y,x+w,y+h),mint if primary else '#193c4c' if active else panel,None if primary else mint if active else '#3a5969',10)
    text(x+w//2,y+h//2,s,17 if h>=46 else 15,dark if primary else mint if active else ink,'b','mm')
def tile(x,y,i,color=mint):
    rect((x,y,x+44,y+50),'#123a3d' if color==mint else '#19384a',color,9)
    text(x+22,y+25,str(i),22,color,'b','mm')
def title(s,note):
    text(46,133,s,35,ink,'b');text(48,181,note,18,gray)
def bottom(note):
    line([(44,706),(980,706)])
    text(45,736,note,15,gray);text(980,736,'Q  /  Power off',15,muted,'b','rm')
def draw(n,mode,data,stage,error):
    global g,buttons
    canvas=Image.new('RGB',(1024,768),bg)
    g=ImageDraw.Draw(canvas);buttons=[]
    line([(0,1),(1024,1)],mint,4)
    rect((45,28,82,65),None,mint,9);line([(54,47),(61,54),(74,39)],mint,4)
    text(98,46,'GDN',27,ink,'b');text(186,47,'OC LABS',15,mint,'b')
    text(297,47,'/    Offline demo',17,gray)
    if mode=='home':
        btn(764,24,101,44,'RC12','12',n==12)
        btn(879,24,101,44,'RC11','11',n==11)
    else:
        text(980,46,f'GDN  0.4.5rc{n}',17,blue,'m','rm')
    line([(0,91),(1024,91)])
    if mode=='home':
        title('Can you catch the missing item?', 'Five items go in. The code should return two pairs and a single item.')
        rect((45,216,979,454),panel,edge,18)
        label(78,257,'INPUT',blue);label(491,257,'ORIGINAL OUTPUT',blue)
        for i in range(5):tile(78+i*56,293,i+1,blue)
        line([(392,317),(442,317)],muted,3);line([(433,308),(443,317),(433,326)],muted,3)
        for i in range(4):tile(493+i*54+(i//2)*34,293,i+1)
        for x in [489,631]:line([(x,355),(x,361),(x+106,361),(x+106,355)],muted,2)
        rect((779,293,823,343),'#342d2b',amber,9);text(801,318,'?',22,amber,'b','mm')
        text(837,318,'Missing',17,amber,'b')
        text(78,407,'The last item disappears. GDN will test two fixes and review both.',19,ink)
        label(48,502,'BEFORE YOU RUN',mint)
        text(48,539,'Run the bundled Python example and its two fixes in this virtual machine.',18,ink)
        text(48,571,'The reviewer is scripted. No live AI, account or internet connection is needed.',17,gray)
        btn(46,615,291,60,'Run demo    /    Enter','run',primary=True)
        btn(354,615,233,60,'Inspect code   /   I','inspect')
        text(978,645,'←  →   Change release',16,muted,'b','rm')
        bottom('Linux preview    /    Powering off clears all results.')
    elif mode=='inspect':
        title('What will run?', 'This demonstration only runs the example bundled with the selected release.')
        rect((46,216,978,577),panel,edge)
        label(72,251,'ORIGINAL  /  batching.py',blue)
        for i,s in enumerate(data):text(72,289+i*26,s,15,ink,'m')
        text(72,518,'GDN runs a scripted builder, two checks and a separate scripted review.',17,gray)
        text(72,547,'Execution is local. No changes are published.',17,gray)
        btn(46,613,293,60,'Run demo    /    Enter','run',primary=True);btn(357,613,190,60,'Back    /    Esc','home')
        bottom('Run only if you approve the example and its candidate code.')
    elif mode=='busy':
        title('Checking the repair', 'The steps below update as the released engine runs.')
        rect((46,220,978,551),panel,edge)
        for i,s in enumerate(['Verify the release and its version','Check the Linux environment','Run the tests and review both fixes','Read the recorded evidence']):
            y=269+i*77
            if i:line([(78,y-40),(942,y-40)])
            c=mint if stage>=i else muted
            dot(90,y,c,7)
            text(121,y,s,19,ink if stage>=i else muted,'b' if i==stage else 'r')
            text(941,y,'Done' if i<stage else 'Running' if i==stage else 'Waiting',16,c,'b','rm')
        text(46,609,'The first run can take a few minutes on an emulated CPU.',18,gray)
        text(46,649,'Leave this window open while GDN works.',17,gray)
        line([(44,706),(980,706)])
        text(45,736,"Scripted demo    /    No publication",15,gray)
    elif mode=='result':
        title('Both fixes passed the tests.', 'The reviewer caught a change in behaviour that neither test covered.')
        for i,a in enumerate(data['attempts']):
            x=46+i*475;c=amber if i==0 else mint
            rect((x,218,x+457,503),panel,edge)
            label(x+25,254,'FIX 0'+str(i+1))
            text(x+430,255,a['review']['disposition'],18,c,'b','rm')
            text(x+25,312,'2 of 2 checks passed',23,ink,'b')
            line([(x+24,349),(x+432,349)])
            rows=(['Keeps item 5, but accepts True as the','batch size. Python treats True as 1.'] if not i else ['Keeps item 5 and rejects True.','Only positive integers are allowed.'])
            for j,s in enumerate(rows):text(x+25,389+j*31,s,18,gray)
            text(x+25,467,'Needs another attempt' if i==0 else 'Ready for human review',16,c,'b')
        dot(55,555,mint,6);text(77,555,'CHECKS_PASSED',17,mint,'m')
        text(303,555,'2 attempts    /    Scripted review    /    Publication disabled',17,gray)
        btn(46,613,324,60,'Inspect evidence    /    Enter','evidence',primary=True)
        btn(390,613,215,60,'Home    /    Esc','home')
        bottom('Results from this run    /    A new run or shutdown clears the evidence.')
    elif mode=='evidence':
        title('Inside the review', 'The code lines and identifiers below come from this run.')
        for i,a in enumerate(data['attempts']):
            y=212+i*105
            rect((46,y,978,y+92),panel,edge)
            label(68,y+27,'FIX 0'+str(i+1)+'   /   '+a['review']['disposition'],amber if not i else mint)
            text(69,y+62,data['lines'][i],17,ink,'m')
            text(954,y+28,'remainder   PASS     controls   PASS',15,gray,'m','rm')
        for j,(key,tag) in enumerate([('candidate_sha256','ACCEPTED CODE'),('bundle_sha256','EVIDENCE BUNDLE')]):
            y=451+j*55
            label(48,y,tag,blue);text(263,y,data['result'][key],16,ink,'m')
        text(47,551,'SHA-256 identifies each record. Independent verification requires a separate clean system.',16,gray)
        text(47,581,'Python '+data['health']['python_version']+'    /    Engine time in this VM: %.2f s'%data['result']['elapsed_seconds_observed'],15,muted)
        btn(46,619,232,56,'Results    /    Esc','result',primary=True)
        btn(296,619,248,56,'Host checks  /  Enter','hashes')
        bottom('Run evidence    /    This preview does not export files.')
    elif mode=='hashes':
        title('Release checks', 'The source ZIP is checked against its published SHA-256 before extraction.')
        label(47,250,'VERIFIED SOURCE ARCHIVE',mint)
        text(47,291,'GDN_0.4.5rc%d_source.zip'%n,19,ink,'m')
        text(47,329,DIGEST[n],17,ink,'m')
        for i,(k,v) in enumerate(data['health']['checks'].items()):
            y=397+(i//2)*48;x=48+(i%2)*475
            text(x,y,k,16,gray,'m');text(x+350,y,v,16,mint,'b','rm')
        text(48,562,'These are partial host checks. They do not certify isolation or program correctness.',17,gray)
        btn(46,619,252,56,'Evidence    /    Esc','evidence',primary=True)
        bottom('OC Labs    /    GDN Phase One    /    Linux preview')
    elif mode=='error':
        title('The demo stopped', 'No passing result was recorded. Press Esc to return home.')
        rect((46,226,978,555),panel,edge)
        label(72,264,'DETAILS',amber)
        for i,s in enumerate(textwrap.wrap(error,83)[:7]):text(72,315+i*29,s,16,ink,'m')
        text(46,606,'Keep this window open and record the message before shutting down.',18,gray)
        bottom('Check the message before attempting another session.')
    elif mode=='exit':
        title('End this session?', 'Powering off clears the results and evidence in memory.')
        btn(46,306,281,60,'Power off    /    Q','power',primary=True)
        btn(347,306,256,60,'Go back    /    Esc','back')
        bottom('No results are sent to OC Labs.')
    return canvas,buttons
