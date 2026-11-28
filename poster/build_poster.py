import re
def svg(n):
    s=open(f'figures/{n}.svg').read()
    s=re.sub(r'<\?xml.*?\?>','',s,flags=re.S); s=re.sub(r'<!DOCTYPE.*?>','',s,flags=re.S); s=re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
    s=re.sub(r'<svg ([^>]*?)width="[^"]*"',r'<svg \1',s,count=1); s=re.sub(r'<svg ([^>]*?)height="[^"]*"',r'<svg \1',s,count=1)
    return s.replace('<svg ','<svg width="100%" ',1)
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Poster A1 — Group 12</title>
<style>
@font-face{{font-family:SG;src:url(fonts/space-grotesk-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:SG;src:url(fonts/space-grotesk-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:SG;src:url(fonts/space-grotesk-latin-700-normal.woff2);font-weight:700}}
@page{{size:594mm 841mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:594mm;height:841mm}}
body{{font-family:Inter;font-size:24pt;line-height:1.3;color:#1c2333;background:#f2f3f7;-webkit-print-color-adjust:exact;print-color-adjust:exact;overflow:hidden;display:flex;flex-direction:column}}
.red{{color:#c23925;font-weight:700}} .or{{color:#d8611f;font-weight:700}}
.hdr{{background:#101b3b;color:#fff;padding:12mm 16mm 9mm}}
.kick{{font-family:SG;font-weight:600;font-size:18pt;color:#b9c4f2}}
h1{{font-family:SG;font-weight:600;font-size:76pt;line-height:1.02;margin:3mm 0 4mm;letter-spacing:-.01em}}
.hrow{{display:flex;justify-content:space-between;align-items:flex-end;gap:12mm}}
.auth{{font-size:20pt;font-weight:500}} .data{{font-size:18pt;color:#d5dbef;margin-top:1.5mm}} .data b{{color:#ffb38f}}
.def{{background:#1d2a52;border-radius:3mm;padding:4mm 6mm;font-size:22pt;line-height:1.3;max-width:255mm}} .def b{{color:#fff}}
.band{{display:grid;grid-template-columns:repeat(4,1fr);gap:6mm;padding:6mm 16mm 0}}
.k{{background:#fff;border-radius:3mm;padding:4mm 5mm;border:.4mm solid #dde1ea}}
.k .q{{font-size:18pt;color:#5a6377;font-weight:600}}
.k b{{display:block;font-family:SG;font-weight:600;font-size:54pt;line-height:1.05;margin:1mm 0 1mm}}
.k p{{font-size:20pt;line-height:1.28}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;padding:6mm 16mm 6mm;flex:1;min-height:0;align-content:stretch}}
.card{{background:#fff;border-radius:3mm;padding:5mm 6mm;border:.4mm solid #dde1ea;display:flex;flex-direction:column}}
.hero{{grid-column:1/-1;border:.9mm solid #3b4257}}
.s2{{grid-column:span 2}}
h2{{font-family:SG;font-weight:600;font-size:30pt;line-height:1.12;margin-bottom:3mm}}
.hero h2{{font-size:38pt}}
.cap{{font-size:18pt;color:#4a5268;line-height:1.3;margin-top:2mm}}
p{{margin-bottom:2.5mm}} p:last-child{{margin-bottom:0}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:6mm;align-items:center}}
.rec{{background:#101b3b;color:#fff;border-color:#101b3b}}
.rec h2{{color:#fff}} .rec ol{{padding-left:9mm;font-size:22pt;line-height:1.3}} .rec li{{margin-bottom:2.5mm}} .rec li b{{color:#ffb38f}}
.wi{{background:#fff;border-radius:2.5mm;padding:3mm;margin-top:auto}}
.wi .cap{{margin-top:1mm}}
.foot{{padding:4mm 16mm;background:#fff;border-top:.4mm solid #dde1ea;font-size:14pt;color:#4a5268;line-height:1.35}} .foot b{{font-family:SG;color:#1c2333;margin-right:2mm}}
.foot h3{{font-family:SG;font-weight:600;font-size:20pt;margin-bottom:1.5mm}}
.foot p,.foot li{{font-size:18pt;line-height:1.3}} .foot ul{{list-style:none}}
.refs{{font-size:13pt!important;line-height:1.3;color:#4a5268;padding-left:5mm}} .refs li{{font-size:13pt!important}}
.qr{{width:42mm;flex:none}} .qrbox{{display:flex;gap:5mm;align-items:center;margin-top:auto}} p.m{{font-size:21pt;line-height:1.32;margin-bottom:3mm}} .qrt{{font-size:16pt;text-align:center;margin-top:1.5mm;color:#4a5268}}
</style></head><body>
<div class="hdr">
<div class="kick">02269 Process Mining, DTU · Group 12 · Case: Nykredit</div>
<h1>Two queues, not the valuation, decide Time&#8209;to&#8209;Yes</h1>
<div class="hrow"><div><div class="auth">Kate O'Reilly, Birgir Snær Ingason, Lukas Alexander Hjortenfeldt, Nuzhat Zahan, Marc Estañol Altadill</div>
<div class="data"><b>Synthetic but representative data from Nykredit:</b> 12,367 loans and 15,078 property valuations, January 2024 to April 2025.</div></div>
<div class="def"><b>Time-to-Yes</b> is the number of calendar days from a customer's financing request to the loan recommendation. Nykredit's target is <b>25 days</b>.</div></div></div>
<div class="band">
<div class="k"><div class="q">Where are the delays?</div><b class="red">61%</b><p>of all waiting sits in two queues: <span class="red">① result handover</span> and <span class="red">② wait to recalculate</span>.</p></div>
<div class="k"><div class="q">What causes the rework?</div><b class="red">58%</b><p>of loans are calculated a second time. Nykredit's documented process allows it.</p></div>
<div class="k"><div class="q">What does it cost?</div><b>+23 days</b><p>for a loan that recalculates. Only 6% of all loans meet the 25-day target.</p></div>
<div class="k"><div class="q">Do centres or segments differ?</div><b>40–43 days</b><p>median in every one of the 15 banking centres. The problem is systemic.</p></div>
</div>
<div class="grid">
<div class="card hero s2"><h2>The valuer takes 23 minutes. The loan waits in two queues.</h2>
{svg('v3_map')}
<div class="cap">All 12,367 loans (slate) and their 15,078 valuations (<span class="or">orange</span>). Line width shows how many loans take a path; labels give the median wait. ② counts all 7,219 loans that recalculate. Intake and closing steps are collapsed.</div></div>

<div class="card"><h2>Two queues hold 61% of all waiting</h2>
{svg('v3_decomp')}
<div style="margin-top:3mm">{svg('v3_weekday')}</div>
<div class="cap">Valuers submit on any weekday, but the loan side picks up 48% of results on a Monday: a weekly batch.</div></div>

<div class="card s2"><h2>Nykredit's own process model allows the loop</h2>
{svg('v3_net')}
<div class="cap">The documented process as a Petri net. <span class="red">Recalculate</span> is an optional step, so a loan that loops still "fits". Verified with Woflan: sound, safe and deadlock-free.</div></div>

<div class="card"><h2>So following the model is slower</h2>
{svg('v3_conf')}
<div class="cap">All loans, checked with alignments in pm4py (Celonis agrees on 57%). Only loans with no loop and no other deviation fit "calculate once".</div></div>

<div class="card"><h2>Recalculating rules out the 25-day target</h2>
{svg('v3_ecdf')}
<div class="cap">Of 7,219 loans that recalculate, 2 meet the target. Without recalculation only 15% do, so both queues need fixing.</div></div>

<div class="card"><h2>How we got here</h2>
<p class="m">We linked every valuation to its loan, discovered the real process with the Inductive Miner (fitness 0.99, precision 0.73; Alpha and Heuristics Miner gave unsound models) and measured where the time goes.</p>
<p class="m"><b>Limits:</b> the data is synthetic, and the what-if assumes nothing else causes the waits. Processors differ in how often loans loop, but only slightly.</p>
<div class="qrbox"><div class="qr">{svg('qr')}</div><p class="m">Code, statistics and the full analysis:<br><b>github.com/kaoreill/<br>nykredit-process-mining</b></p></div></div>

<div class="card rec"><h2>Push the result, calculate once</h2>
<ol><li><b>Push</b> each result to the loan when it is submitted, not in a weekly batch.</li>
<li><b>Calculate once</b>, on the day the result arrives.</li>
<li><b>Pilot</b> centre by centre, with centres not yet switched as controls.</li></ol>
<div class="wi">{svg('v3_whatif')}<div class="cap">What-if: both queues capped at 2 days, nothing else changed. An upper bound.</div></div></div>
</div>
<div class="foot"><b>References</b> <span>van der Aalst, <i>Process Mining</i>, Springer 2016 · Leemans et al., Inductive Miner, BPM Workshops 2013 · Adriansyah et al., alignments, EDOC 2011 · Muñoz-Gama &amp; Carmona, ETC precision, BPM 2010 · Verbeek et al., Woflan, Computer J. 2001 · Berti et al., PM4Py, ICPM 2019 · Ghahfarokhi et al., OCEL, ADBIS 2021</span></div>
</body></html>'''
open('poster/poster.html','w').write(html)
