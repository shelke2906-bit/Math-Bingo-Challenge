import random
import time
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title='Math Bingo Challenge', page_icon='🎯', layout='centered')
st.markdown('''<style>
.stApp {background: radial-gradient(ellipse at top,#203d65,#071426 75%); color:#f5d787;}
[data-testid="stHeader"] {background:transparent;}
h1,h2,h3,p,label {color:#f5d787 !important;}
.stButton button,.stFormSubmitButton button {background:#f5d787!important;border:1px solid #d4af37!important;border-radius:9px;min-height:44px;}
.stButton button p,.stFormSubmitButton button p {color:black!important;font-weight:bold!important;}
.stButton button:disabled {background:#176b4d!important;opacity:1!important;}
.stButton button:disabled p {color:white!important;}
[data-testid="stMetricValue"] {color:#f5d787;}
[data-testid="stHorizontalBlock"] {gap:6px;}
</style>''',unsafe_allow_html=True)
st.markdown("""
<style>
.royal-header {
    text-align: center;
    border: 2px solid #d4af37;
    border-radius: 15px;
    padding: 14px !important;
    background: #08182f;
}
.royal-header .credit-label {
    color: #e9d7a3;
    font-size: 14px;
    margin-top: 8px;
}
.royal-header .credit-name {
    color: #ffffff;
    font-size: clamp(15px, 3.5vw, 19px);
    font-weight: 700;
    line-height: 1.35;
}
.royal-header .event-banner {
    background: transparent;
    color: #f5d787;
    border-radius: 0;
    padding: 0;
    margin-top: 10px;
}
.event-banner .event-title {
    font-size: clamp(20px, 5vw, 29px);
    font-weight: 900;
    color: #f5d787;
    line-height: 1.2;
}
.event-banner .event-date {
    font-size: 15px;
    font-weight: 800;
    margin-top: 4px;
}
.project-heading {
    text-align: center;
    margin: 14px 0 0;
}
.royal-header h1,
.royal-header h2,
.royal-header h3,
.royal-header p {
    margin: 0 !important;
    padding: 3px !important;
    line-height: 1.2 !important;
}

.royal-header hr {
    margin: 5px 0 !important;
}

.royal-header h1 {
    font-size: 24px !important;
}

.royal-header h2 {
    font-size: 22px !important;
}

.royal-header h3 {
    font-size: 16px !important;
}
</style>
<div class="royal-header">
    <h1>K.T.H.M. COLLEGE</h1>
    <h3>DEPARTMENT OF MATHEMATICS</h3>
    <hr style="border-color:#d4af37;">
    <div class="credit-label">Under the Guidance of</div>
    <div class="credit-name">Prof. Dr. Anjali K. Shinde</div>
    <div class="credit-label">Designed by</div>
    <div class="credit-name">Atharv P. Shelke &amp; Kavita Mandape</div>
    <div class="event-banner">
        <div class="event-title">NATIONAL MATHEMATICS DAY</div>
        <div class="event-date">22 DECEMBER 2026</div>
    </div>
</div>
""", unsafe_allow_html=True)
st.markdown('<div class="project-heading"><h1 style="padding:0">Math Bingo Challenge</h1><p>Solve • Learn • Win</p></div>', unsafe_allow_html=True)

def question(level):
    if level == 'Beginner':
        a,b=random.randint(1,9),random.randint(1,9)
        return f'{a}+{b}',a+b
    if level == 'Easy':
        a,b=sorted([random.randint(1,30),random.randint(1,30)],reverse=True)
        return f'{a}−{b}',a-b
    if level == 'Medium':
        a,b=random.randint(2,12),random.randint(2,10)
        return f'{a}×{b}',a*b
    if level == 'Hard':
        a,b=random.randint(2,20),random.randint(2,12)
        return f'{a*b}÷{b}',a
    a,b,c=[random.randint(2,12) for _ in range(3)]
    return f'{a}+{b}×{c}',a+b*c

def bingo_lines(n):
    return [list(range(i*n,(i+1)*n)) for i in range(n)]+[list(range(i,n*n,n)) for i in range(n)]+[[i*n+i for i in range(n)],[i*n+n-1-i for i in range(n)]]

def start(n,level,mode,name):
    qs=[]
    seen=set()
    while len(qs)<n*n:
        q=question(level)
        if q[0] not in seen:
            qs.append(q);seen.add(q[0])
    st.session_state.game=dict(n=n,level=level,mode=mode,name=name,qs=qs,done=[],selected=0,score=0,attempts=0,wrong=0,streak=0,bingos=0,start=time.monotonic(),end=None,reason='',msg='',celebrate=False,answer_id=0)

def finish(g,reason):
    g['end']=time.monotonic();g['reason']=reason

if 'game' not in st.session_state:
    st.session_state.game=None

with st.expander('Game settings',expanded=st.session_state.game is None):
    name=st.text_input('Player name (optional)',max_chars=40)
    size=st.radio('Board size',[3,5],format_func=lambda n:f'{n} × {n}',horizontal=True)
    level=st.selectbox('Difficulty',['Beginner','Easy','Medium','Hard','Expert'])
    mode=st.selectbox('Game mode',['Full Bingo','Time Challenge','Survival Mode'])
    st.caption('Full: solve all cells | Time: 60 seconds | Survival: 3 mistakes')
    if st.button('Start New Game',use_container_width=True):
        start(size,level,mode,name.strip() or 'Player');st.rerun()

if st.session_state.game is None:
    st.info('Choose your settings and start a new game.')
else:
    @st.fragment(run_every=1)
    def play():
        g=st.session_state.game
        n=g['n']
        elapsed=int((g['end'] if g['end'] is not None else time.monotonic())-g['start'])
        if g['end'] is None and g['mode']=='Time Challenge' and elapsed>=60:
            finish(g,'Time is up!')
        st.write(f"**{g['name']} | {n} × {n} | {g['level']} | {g['mode']}**")
        a,b,c=st.columns(3)
        a.metric('Score',g['score']);b.metric('Bingo',f"{g['bingos']}/{2*n+2}")
        t=max(0,60-elapsed) if g['mode']=='Time Challenge' else elapsed
        c.metric('Time',f'{t//60:02d}:{t%60:02d}')
        st.progress(len(g['done'])/(n*n))
        st.write(f"Correct: {len(g['done'])}/{n*n} | Streak: {g['streak']}")
        if g['mode']=='Survival Mode':
            st.write('Lives: '+'❤️ '*max(0,3-g['wrong']))
        for i in range(n):
            cols=st.columns(n)
            for j in range(n):
                k=i*n+j
                solved=k in g['done']
                label=('✓ ' if solved else '▸ ' if k==g['selected'] else '')+g['qs'][k][0]
                if cols[j].button(label,key=f'cell_{k}',disabled=solved or g['end'] is not None,use_container_width=True):
                    g['selected']=k;g['answer_id']+=1;g['msg']='';st.rerun(scope='fragment')
        if g['end'] is None:
            k=g['selected']
            st.subheader('Solve: '+g['qs'][k][0])
            with st.form(f"answer_{g['answer_id']}",clear_on_submit=True):
                raw=st.text_input('Your answer',placeholder='Enter an integer')
                submit=st.form_submit_button('Submit Answer',use_container_width=True)
            components.html("""<script>
            (() => {
                const doc = window.parent.document;
                let tries = 0;
                const focusAnswer = () => {
                    const input = doc.querySelector('input[placeholder="Enter an integer"]');
                    if (input && !input.disabled) {
                        input.focus({preventScroll: true});
                        return;
                    }
                    if (++tries < 20) setTimeout(focusAnswer, 50);
                };
                setTimeout(focusAnswer, 80);
            })();
            </script>""" + f"<!-- answer {g['answer_id']} -->", height=0, width=0)
            if submit:
                if g['mode']=='Time Challenge' and time.monotonic()-g['start']>=60:
                    finish(g,'Time is up!');st.rerun(scope='fragment')
                try: value=int(raw.strip())
                except ValueError:
                    g['msg']='Incorrect input. Enter a whole number.'
                    g['answer_id']+=1;st.rerun(scope='fragment')
                g['attempts']+=1
                if value==g['qs'][k][1] and k not in g['done']:
                    g['done'].append(k);g['score']+=10;g['streak']+=1
                    g['msg']='Correct answer!'
                    if g['streak']%3==0:
                        g['score']+=20;g['msg']+=' Streak bonus +20!'
                    count=sum(all(x in g['done'] for x in line) for line in bingo_lines(n))
                    if count>g['bingos']:
                        g['score']+=50*(count-g['bingos']);g['bingos']=count;g['celebrate']=True;g['msg']+=' BINGO!'
                    if len(g['done'])==n*n:
                        g['score']+=100;finish(g,'Full Bingo!')
                    else:
                        g['selected']=next(x for x in range(n*n) if x not in g['done'])
                else:
                    g['wrong']+=1;g['streak']=0;g['score']-=5;g['msg']='Incorrect. Try again!'
                    if g['mode']=='Survival Mode' and g['wrong']>=3:
                        finish(g,'No lives remaining!')
                g['answer_id']+=1;st.rerun(scope='fragment')
        if g['msg']:
            (st.error if g['msg'].startswith('Incorrect') else st.success)(g['msg'])
        if g['celebrate']:
            st.balloons();g['celebrate']=False
        if g['end'] is not None:
            st.subheader('🏆 Result Card')
            st.info(g['reason'])
            accuracy=100*len(g['done'])/g['attempts'] if g['attempts'] else 0
            st.write(f"Score: {g['score']} | Accuracy: {accuracy:.1f}% | Time: {int(g['end']-g['start'])} seconds")
        if st.button('Reset Current Game',use_container_width=True):
            start(n,g['level'],g['mode'],g['name']);st.rerun()
    play()
st.markdown('---')
st.caption('Department of Mathematics | K.T.H.M. College, Nashik')
