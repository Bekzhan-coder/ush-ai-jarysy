# 2-сайтты (/2/) негізгі index.html-ден жасайды. Негізгі сайт өзгерсе, осыны қайта іске қос: python3 make-site2.py
import re
s=open('index.html').read()
R=[("'rr2-","'rr3-"),("fetch('books/","fetch('../books/"),("fetch('quran/","fetch('../quran/"),
   ("loadScript('pdf.min.js')","loadScript('../pdf.min.js')"),("workerSrc='pdf.worker.min.js'","workerSrc='../pdf.worker.min.js'"),
   ("loadScript('jszip.min.js')","loadScript('../jszip.min.js')")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
# 2-сайтта топтар жоқ: бәрі бір рейтингте (бэкендте бәрі 1-топ болып жазылады)
R2=[("let regGrp=0;","let regGrp=1;"),
    ('<div id="rGrpWrap">','<div id="rGrpWrap" class="hidden">'),
    ("$('rGrpWrap').classList.toggle('hidden',loginMode);",""),
    ("function pickGroup(){","function pickGroup(){api({a:'setgroup',token:acc.token,grp:1}).then(r=>{if(r.ok){acc.grp=1;LS.set('rr3-acc',acc);boardAt=0;if(location.hash==='#rating')loadBoard()}}).catch(()=>{});return;"),
    ("+(acc.grp?' ('+acc.grp+'-топ)':'')",""),
    ("const adm=!!(board&&board.admin);","const adm=false;"),
    ("const G=adm?admG:(acc&&acc.grp);","const G=0;"),
    ("const QX=false;","const QX=true;")]
for a,b in R2:
    assert a in s,a; s=s.replace(a,b)
s=re.sub(r'config\.js\?v=\d+','config.js?v=1',s)
open('2/index.html','w').write(s)
