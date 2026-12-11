# 2-сайтты (/2/) негізгі index.html-ден жасайды. Негізгі сайт өзгерсе, осыны қайта іске қос: python3 make-site2.py
import re
s=open('index.html').read()
R=[("'rr2-","'rr3-"),("fetch('books/","fetch('../books/"),("fetch('quran/","fetch('../quran/"),
   ("loadScript('pdf.min.js')","loadScript('../pdf.min.js')"),("workerSrc='pdf.worker.min.js'","workerSrc='../pdf.worker.min.js'"),
   ("loadScript('jszip.min.js')","loadScript('../jszip.min.js')")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
# 2-сайт: топтар бар, бірақ жеке рейтинг барлығына ортақ + топтық есеп + ең ұзақ серия (Бекжан, 2026-12-11)
R2=[("const SITE2=false;","const SITE2=true;"),
    ("const adm=!!(board&&board.admin);","const adm=false;"),
    ("const G=adm?admG:(acc&&acc.grp);","const G=0;"),
    ("Топты бір рет таңдайсың. Рейтингте тек өз тобыңдағылар көрінеді.","Топты бір рет таңдайсың. Рейтингте жеке ұпайлармен бірге топтардың жалпы ұпайы да көрсетіледі."),
    ]
for a,b in R2:
    assert a in s,a; s=s.replace(a,b)
s=re.sub(r'config\.js\?v=\d+','config.js?v=3',s)
open('2/index.html','w').write(s)
