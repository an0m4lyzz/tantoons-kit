f=r'C:\tantoons\studio\rail_grind\cast.py';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("ov(.106,.030,.056);ov(.108,.076,.028);on(6.4,PI-.68,.004);on(5.6,PI-.64,.002)","ov(.106,.034,.062);ov(.108,.090,.040);on(6.4,PI-.68,.020);on(5.6,PI-.64,.007)")
open(f,'w',encoding='utf-8').write(s);print('patch6 ok')
