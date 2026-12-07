# 2-сайтты (/2/) негізгі index.html-ден жасайды. Негізгі сайт өзгерсе, осыны қайта іске қос: python3 make-site2.py
import re
s=open('index.html').read()
R=[("'rr2-","'rr3-"),("fetch('books/","fetch('../books/"),("fetch('quran/","fetch('../quran/"),
   ("loadScript('pdf.min.js')","loadScript('../pdf.min.js')"),("workerSrc='pdf.worker.min.js'","workerSrc='../pdf.worker.min.js'"),
   ("loadScript('jszip.min.js')","loadScript('../jszip.min.js')")]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
s=re.sub(r'config\.js\?v=\d+','config.js?v=1',s)
open('2/index.html','w').write(s)
