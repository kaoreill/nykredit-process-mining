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
body{{font-family:Inter;font-size:18pt;line-height:1.32;color:#1c2333;background:#f2f3f7;-webkit-print-color-adjust:exact;print-color-adjust:exact;overflow:hidden;display:flex;flex-direction:column}}
.red{{color:#c23925;font-weight:700}} .or{{color:#d8611f;font-weight:700}}
.hdr{{background:#101b3b;color:#fff;padding:11mm 16mm 8mm}}
.kick{{font-family:SG;font-weight:600;font-size:16pt;color:#b9c4f2}}
h1{{font-family:SG;font-weight:600;font-size:62pt;line-height:1.02;margin:2.5mm 0 4mm;letter-spacing:-.01em}}
.hrow{{display:flex;justify-content:space-between;align-items:flex-end;gap:12mm}}
.auth{{font-size:17pt;font-weight:500}} .data{{font-size:16pt;color:#d5dbef;margin-top:1.5mm}} .data b{{color:#ffb38f}}
.def{{background:#1d2a52;border-radius:3mm;padding:3.5mm 6mm;font-size:19pt;line-height:1.3;max-width:205mm}} .def b{{color:#fff}}
.band{{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;padding:5mm 16mm 0}}
.k{{background:#fff;border-radius:3mm;padding:3.5mm 5mm;border:.4mm solid #dde1ea}}
.k .q{{font-size:15pt;color:#5a6377;font-weight:600}}
.k b{{display:block;font-family:SG;font-weight:600;font-size:44pt;line-height:1.05;margin:.5mm 0 .8mm}}
.k p{{font-size:17pt;line-height:1.28}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;padding:5mm 16mm 5mm;flex:1;min-height:0;align-content:stretch}}
.card{{background:#fff;border-radius:3mm;padding:4.5mm 5mm;border:.4mm solid #dde1ea;display:flex;flex-direction:column}}
.hero{{border:.9mm solid #3b4257}}
.s2{{grid-column:span 2}} .s3{{grid-column:span 3}} .s4{{grid-column:1/-1}}
h2{{font-family:SG;font-weight:600;font-size:23pt;line-height:1.14;margin-bottom:2.5mm}}
.hero h2{{font-size:32pt}}
.cap{{font-size:15pt;color:#4a5268;line-height:1.3;margin-top:2mm}}
p{{margin-bottom:2mm}} p:last-child{{margin-bottom:0}}
ul.b{{padding-left:5.5mm;font-size:17pt;line-height:1.3}} ul.b li{{margin-bottom:1.8mm}}
table{{border-collapse:collapse;width:100%;font-size:17pt;margin:1mm 0 1.5mm}}
th{{text-align:left;font-weight:600;color:#5a6377;font-size:14pt;border-bottom:.45mm solid #1c2333;padding:.8mm 1.4mm}}
td{{padding:1mm 1.4mm;border-bottom:.25mm solid #e3e6ee}}
td.r,th.r{{text-align:right;font-variant-numeric:tabular-nums}}
tr.hl td{{background:#e9ecf3;font-weight:700}} tr.ref td{{color:#5a6377;font-style:italic;font-size:15pt}}
.ok{{color:#1c2333;font-weight:700}} .no{{color:#8a93a8}}
.v{{display:grid;grid-template-columns:auto 1fr;gap:1.4mm 3mm;font-size:17pt;line-height:1.28;margin-bottom:3mm}} .v b{{font-family:SG;font-weight:600}}
.rec{{background:#101b3b;color:#fff;border-color:#101b3b;display:grid;grid-template-columns:1.25fr 1fr 0.95fr;gap:8mm;align-items:center}}
.rec h2{{color:#fff;font-size:30pt}} .rec ol{{padding-left:8mm;font-size:19pt;line-height:1.32}} .rec li{{margin-bottom:2mm}} .rec li b{{color:#ffb38f}}
.succ{{background:#1d2a52;border-radius:2.5mm;padding:3.5mm 4.5mm;font-size:17pt;line-height:1.35}} .succ b{{color:#fff}}
.wi{{background:#fff;border-radius:2.5mm;padding:3mm}}
.foot{{display:grid;grid-template-columns:1.2fr 1.6fr auto;gap:8mm;padding:4mm 16mm;background:#fff;border-top:.4mm solid #dde1ea;align-items:center}}
.foot h3{{font-family:SG;font-weight:600;font-size:16pt;margin-bottom:1mm}}
.foot p{{font-size:14pt;line-height:1.3;color:#4a5268}}
.qrb{{display:flex;gap:4mm;align-items:center}} .qr{{width:30mm}} .qrb p{{font-size:14pt}}
</style></head><body>
<div class="hdr">
<div class="kick">02269 Process Mining, DTU · Group 12 · Case: Nykredit</div>
<h1>Two queues, not the valuation, decide Time&#8209;to&#8209;Yes</h1>
<div class="hrow"><div><div class="auth">Kate O'Reilly, Birgir Snær Ingason, Lukas Alexander Hjortenfeldt, Nuzhat Zahan, Marc Estañol Altadill</div>
<div class="data"><b>Synthetic but representative data from Nykredit:</b> 202,833 events for 12,367 loans and 15,078 property valuations, January 2024 to April 2025.</div></div>
<div class="def"><b>Time-to-Yes</b> is the number of calendar days from a customer's financing request to the loan recommendation. Nykredit's target is <b>25 days</b>.</div></div></div>
<div class="band">
<div class="k"><div class="q">Where are the delays?</div><b class="red">61%</b><p>of all waiting sits in two queues: <span class="red">① result handover</span> and <span class="red">② wait to recalculate</span>.</p></div>
<div class="k"><div class="q">What causes the rework?</div><b class="red">58%</b><p>of loans are calculated a second time. Nykredit's documented process allows it.</p></div>
<div class="k"><div class="q">What does it cost?</div><b>+23 days</b><p>for a loan that recalculates. Only 6% of all loans meet the 25-day target.</p></div>
<div class="k"><div class="q">Do centres or segments differ?</div><b>40–43 days</b><p>median in every one of the 15 banking centres. The problem is systemic.</p></div>
</div>
<div class="grid">

<div class="card hero s3"><h2>The valuer takes 23 minutes. The loan waits in two queues.</h2>
{svg('v3_map')}
<div class="cap">All 12,367 loans (slate) and 15,078 valuations (<span class="or">orange</span>); width shows how many loans take a path, labels the median wait. ② counts all 7,219 loans that recalculate.</div></div>

<div class="card"><h2>One object-centric log, two views</h2>
{svg('v4_om')}
<ul class="b" style="margin-top:2.5mm"><li>Every order matched 1:1 to its valuation on property and timestamp (15,078 of 15,078).</li>
<li>All 3,004 re-orders value the <i>same</i> property again: real rework, not an artefact of flattening.</li>
<li>Object-centric view to find the waits; loan-level log for discovery and conformance, because the to-be model is loan-level.</li></ul></div>

<div class="card"><h2>Two queues hold 61% of all waiting</h2>
{svg('v4_v3_decomp')}
<div style="margin-top:3mm">{svg('v4_v3_weekday')}</div>
<div class="cap">Valuers submit on any weekday, but the loan side picks up 48% of results on a Monday. 63% of re-orders are placed while the previous result is already waiting.</div></div>

<div class="card s2"><h2>Nykredit's own process model allows the loop</h2>
{svg('v3_net')}
<div class="cap">The documented process as a Petri net. <span class="red">Recalculate</span> is an optional step, so a loan that loops still "fits". Intake (5 steps) is collapsed here; the full net has 15 places and 16 transitions.</div></div>

<div class="card"><h2>So following the model is slower</h2>
{svg('v4_v3_conf')}
<div class="cap">All loans, checked with alignments. Only loans with no loop and no other deviation fit "calculate once".</div></div>

<div class="card"><h2>Inductive Miner (noise 0.2) is the best sound model</h2>
<table><tr><th>Discovered model</th><th class="r">Fitness</th><th class="r">Precision</th><th>Sound</th></tr>
<tr><td>Alpha</td><td class="r">0.86</td><td class="r">–</td><td class="no">no</td></tr>
<tr><td>Heuristics</td><td class="r">0.83</td><td class="r">–</td><td class="no">no</td></tr>
<tr><td>Inductive</td><td class="r">1.00</td><td class="r">0.48</td><td class="ok">yes</td></tr>
<tr class="hl"><td>Inductive, 0.2</td><td class="r">0.99</td><td class="r">0.73</td><td class="ok">yes</td></tr>
<tr class="ref"><td>To-be (reference)</td><td class="r">0.97</td><td class="r">0.94</td><td>yes</td></tr></table>
{svg('v4_sweep')}
<div class="cap">– : precision is not meaningful for an unsound net. The 0.2 model contains the loop.</div></div>

<div class="card"><h2>Recalculating rules out the 25-day target</h2>
{svg('v4_v3_ecdf')}
<div class="cap">Of 7,219 loans that recalculate, 2 meet the target. Without recalculation only 15% do, so both queues need fixing.</div></div>

<div class="card"><h2>Processors differ, but only slightly</h2>
{svg('v4_funnel')}
<div class="cap">Each dot is a processor; filled dots fall outside the 95% limits (dashed). That is 15 of 75, where about 4 are expected by chance. The effect remains after controlling for centre, segment and property type, but explains only about 1% of the variation.</div></div>

<div class="card"><h2>Verified, and checked in two tools</h2>
<div class="v"><b>Sound</b><span>Woflan: the to-be net can always finish, and finishes cleanly.</span>
<b>Safe</b><span>A state machine: one token at a time, 15 reachable markings.</span>
<b>No deadlock</b><span>The only dead marking is the final one.</span>
<b>Token game</b><span>Reproduces exactly the 4 intended runs.</span></div>
<p style="font-size:17pt"><b>pm4py</b> (open source): discovery, alignments and verification. <b>Celonis</b> (commercial, object-centric): process explorer and adherence checking. Both find 57% of loans fit the to-be model.</p></div>

<div class="card s4 rec"><div><h2>Push the result, calculate once</h2>
<ol><li><b>Push</b> each valuation result to the loan when it is submitted, not in a weekly batch.</li>
<li><b>Calculate once</b>, on the day the result arrives, and share how the low-recalculation processors work.</li>
<li><b>Pilot</b> centre by centre, with centres not yet switched as controls, monitored in Celonis.</li></ol></div>
<div class="succ"><b>Success in the pilot:</b> results reach the loan within 2 working days, the recalculation rate halves to below 29%, and median Time-to-Yes falls below 30 days.</div>
<div class="wi">{svg('v4_v3_whatif')}<div class="cap" style="margin-top:1mm">What-if: both queues capped at 2 days, nothing else changed. An upper bound.</div></div></div>
</div>
<div class="foot">
<div><h3>Limitations</h3><p>Synthetic data: confirm on production logs. Time-to-Yes counts calendar days; the batch runs on working days. The what-if assumes nothing else causes the waits. The processor effect is observational.</p></div>
<div><h3>References</h3><p>van der Aalst, <i>Process Mining</i>, Springer 2016 · Leemans et al., Inductive Miner, BPM Workshops 2013 · Adriansyah et al., alignments, EDOC 2011 · Muñoz-Gama &amp; Carmona, ETC precision, BPM 2010 · Verbeek et al., Woflan, Computer J. 2001 · Berti et al., PM4Py, ICPM 2019 · Ghahfarokhi et al., OCEL, ADBIS 2021</p></div>
<div class="qrb"><div class="qr">{svg('qr')}</div><p><b>Code and full analysis</b><br>github.com/kaoreill/<br>nykredit-process-mining</p></div>
</div>
</body></html>'''
open('poster/poster.html','w').write(html)
