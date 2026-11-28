import re
def svg(n):
    s=open(f'figures/{n}.svg').read()
    s=re.sub(r'<\?xml.*?\?>','',s,flags=re.S); s=re.sub(r'<!DOCTYPE.*?>','',s,flags=re.S); s=re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
    s=re.sub(r'<svg ([^>]*?)width="[^"]*"',r'<svg \1',s,count=1); s=re.sub(r'<svg ([^>]*?)height="[^"]*"',r'<svg \1',s,count=1)
    return s.replace('<svg ','<svg width="100%" ',1)
def tag(*cs): return '<span class="tags">'+''.join(f'<em>{c}</em>' for c in cs)+'</span>'
def card(sec,title,h,body,cls='',rq=()):
    return f'<div class="card {cls}"><div class="lab"><span>§{sec} {title}</span>{tag(*rq)}</div><h2>{h}</h2>{body}</div>'
RQ=[('RQ1','Where do valuation delays arise?','Two queues: result handover and recalculation wait.','§2 §6'),
('RQ2','What causes rework?','Loop allowed by design; re-orders while results wait.','§4 §5 §6'),
('RQ3','Do regions or centres differ?','No: every banking centre takes 40–43 days.','§7 §8'),
('RQ4','Do property types or segments differ?','Only weakly (bias-corrected V ≤ 0.04).','§8'),
('RQ5','What is the impact on Time-to-Yes?','Loop adds 23 days; fixing both: up to 79%.','§7 §9')]
rqs=''.join(f'<div class="rq"><div><b>{a}</b><span class="q">{q}</span></div><p>{ans}</p><i>{sec}</i></div>' for a,q,ans,sec in RQ)
C=[]
C.append(card(1,'DATA · EVENT-LOG CONSTRUCTION','Two views of one log: object-centric to locate, flattened to check',f'''
<div class="fig">{svg('om')}</div>
<ol class="steps">
<li><b>Orders ↔ valuations</b> on <code>(property, ts)</code>: 1:1 for all 15,078, to the second; re-orders carry the replaced valuation's ID.</li>
<li><b>Results:</b> 12,754 receive events = 12,506 valuations; <b>2,572 never received</b>.</li>
<li><b>Flattened on Loan</b> for §3–§5 (82 variants): the to-be BPMN is loan-level.</li></ol>
<div class="callout b"><b>Not a flattening artefact:</b> all 3,004 re-orders re-value the <i>same</i> property.</div>''',rq=()))
C.append(card(2,'AS-IS · OBJECT-CENTRIC DIRECTLY-FOLLOWS GRAPH','The valuer step is short; the loan waits in two queues',f'''
<div class="fig">{svg('map')}</div>
<div class="cap">② 7,219 loans (58%) recalculate: 6,876 via this edge, 343 via Update customer. §6 splits Order → Receive into queue, Perform → Submit (a timestamp gap, not measured work) and handover.</div>''','s2',('RQ1',)))
C.append(card(3,'DISCOVERY · ALGORITHM CHOICE','IMf (0.2) is sound, fits 99%, and rediscovers the loop',f'''
<table><tr><th>Discovered model</th><th class="r">Fitness</th><th class="r">Precision</th><th>Sound</th></tr>
<tr><td>Alpha</td><td class="r">0.86</td><td class="r">–</td><td class="no">no</td></tr>
<tr><td>Heuristics 0.9</td><td class="r">0.83</td><td class="r">–</td><td class="no">no</td></tr>
<tr><td>Inductive (IM)</td><td class="r">1.00</td><td class="r">0.48</td><td class="ok">yes</td></tr>
<tr class="hl"><td>IMf, noise 0.2</td><td class="r">0.99</td><td class="r">0.73</td><td class="ok">yes</td></tr>
<tr class="ref"><td colspan="4">Reference (hand-built, not a contest): to-be 0.97 / 0.94</td></tr></table>
<div class="fig">{svg('sweep')}</div>
<p class="small">0.2: lowest threshold with fitness ≥ 0.99 and top precision. IMf contains a loop over <i>order → calculate → receive → update</i>.</p>''',rq=('RQ1',)))
C.append(card(4,'NORMATIVE MODEL · TO-BE AS A WORKFLOW NET + VERIFICATION','The documented process is sound, but permits the loop',f'''
<div class="fig">{svg('net')}</div>
<p class="small"><b>Verified:</b> Woflan-sound; a state machine, so safe and bounded (15 markings); the token game gives exactly 4 runs.</p>''','s2',('RQ2',)))
C.append(card(5,'CONFORMANCE · TWO REFERENCE MODELS','Conformance predicts speed only once the loop is ruled out',f'''
<div class="two" style="grid-template-columns:1.1fr 1fr;gap:5mm"><div>{svg('confbars')}</div><div>
<p class="small">Loans that fit the documented model are <i>slower</i>, because it permits the loop.</p>
<p class="small"><b>Loop-only comparison:</b> among loans that fit it exactly, those that loop take <b>56.7 d</b> (0% on target); the rest take <b>25.9 d</b> (43%).</p>
<p class="small">These 1,245 loans are exactly the ones that fit "calculate once". Bars show % of loans.</p></div></div>
<table><tr><th>Top deviations vs "calculate once"</th><th class="r">Loans</th></tr>
<tr><td>Extra Prepare calculation (the loop)</td><td class="r">7,219</td></tr>
<tr><td>Re-order valuation (≥ 2 orders)</td><td class="r">2,626</td></tr>
<tr><td>Repeated Update loan</td><td class="r">1,621</td></tr></table>
<div class="cap">Alignments; token replay agrees on every trace.</div>''','s2',('RQ1','RQ2')))
C.append(card(6,'PERFORMANCE · WAITING TIME','Two queues hold 61% of all waiting',f'''
<div class="fig">{svg('decomp')}</div>
<div class="cap">Exact partition of each loan's timeline (valuation parts from the OCEL).</div>
<div class="fig" style="margin-top:2mm">{svg('weekday')}</div>
<p class="small">48% of results arrive on a <b>Monday</b> (no weekend events). <b>63% of re-orders</b> are placed while the previous result is already submitted and waiting.</p>''',rq=('RQ1','RQ2')))
C.append(card(7,'PERFORMANCE · DOTTED CHART AND TIME-TO-YES','The loop rules out 25 days, and even loop-free loans mostly miss it',f'''
<div class="two"><div>{svg('dotted')}<div class="cap">350 random loans, sorted by Time-to-Yes.</div></div>
<div>{svg('ecdf')}<div class="cap">Loop: median 55.7 d, 2 of 7,219 on target. Loop-free: 33.0 d, only <b>15%</b> on target, so both queues need fixing.</div>
<div class="callout" style="margin-top:2.5mm"><b>0 of 15</b> banking centres have a median ≤ 25 d (all 40–43 d).</div></div></div>''','s2',('RQ3','RQ5')))
C.append(card(8,'ROOT CAUSE · IS IT THE PROCESSOR?','The loop is systemic; processors add a small, real effect',f'''
<div class="fig">{svg('funnel')}</div>
<p class="small">15 of 75 outside 95% limits (≈4 expected). Significant after controlling for centre, segment and property (LR p &lt; 10⁻¹⁰) but small: <b>ICC 1.1%</b>; bias-corrected V 0.09 (segment 0.04, property 0.02, centre and region 0). <i>Consistent with</i> a modest work-practice effect.</p>''',rq=('RQ2','RQ3','RQ4')))
C.append(f'''<div class="card rec s2"><div class="lab"><span>§9 RECOMMENDATION AND PILOT DESIGN</span>{tag('RQ5')}</div><h2>Push the result, calculate once, and test it with a staggered rollout</h2>
<div class="two" style="grid-template-columns:1.15fr 1fr;gap:6mm"><div>
<ol class="recl"><li><b>Push the result</b> on submit instead of the weekly batch: targets queue ① and re-orders.</li>
<li><b>Calculate once</b>, same day, owned by the receiver; drop the loop from the to-be; share low-loop processors' practice.</li>
<li><b>Stepped-wedge pilot</b> across banking centres (not-yet-switched centres are controls), monitored in Celonis against "calculate once".</li></ol>
<p class="succ"><b>Success vs controls:</b> handover ≤ 2 business days · loop rate &lt; 29% (halved) · median Time-to-Yes ≤ 30 d · &gt; 25% on target.</p></div>
<div class="whatif">{svg('whatif')}<div class="cap" style="color:#5a6377"><b>What-if:</b> waits capped at 2 d, no capacity limits (<b>upper bound</b>). "Calc once" lowers the median more but helps only the 58% that loop, which land near 28 d; "push" helps every loan.</div></div></div></div>''')
C.append(f'''<div class="card lim"><div class="lab"><span>LIMITATIONS</span></div>
<ul class="lim">
<li><b>Synthetic data:</b> confirm on production logs.</li>
<li>Calendar-day Time-to-Yes vs business-day batching.</li>
<li>No rejections: 1,102 loans skip approval (11,293 submit events come from 11,265 loans); all end in a recommendation.</li>
<li>What-if assumes nothing else (documents, backlog) causes the wait.</li>
<li>Processor effect is observational.</li></ul>
<div class="code"><div class="qr">{svg('qr')}</div><div><div class="lab" style="margin:0 0 1mm"><span>CODE &amp; PIPELINE</span></div><p class="small"><b>github.com/kaoreill/<br>nykredit-process-mining</b></p><p class="cap">Every number and figure, from raw CSVs to this poster.</p></div></div></div>''')
C.append(f'''<div class="card refs"><div class="lab"><span>TOOLS AND REFERENCES</span></div>
<p class="small"><b>pm4py 2.7</b>: miners, alignments, Woflan. <b>Celonis OCPM</b>: same conformance (57%); used for pilot monitoring.</p>
<ol class="ref">
<li>van der Aalst, <i>Process Mining: Data Science in Action</i>, Springer, 2016.</li>
<li>Leemans, Fahland, van der Aalst, IM for infrequent behaviour, BPM Workshops 2013.</li>
<li>Muñoz-Gama, Carmona, ETC precision, BPM 2010.</li>
<li>Adriansyah, van Dongen, van der Aalst, cost-based alignments, EDOC 2011.</li>
<li>Verbeek, Basten, van der Aalst, Woflan, <i>Computer J.</i> 2001.</li>
<li>Berti, van Zelst, van der Aalst, PM4Py, ICPM Demo 2019.</li>
<li>Ghahfarokhi et al., OCEL standard, ADBIS 2021.</li>
<li>Bergsma, bias-corrected Cramér's V, <i>J. Korean Stat. Soc.</i> 2013.</li></ol></div>''')
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Poster A1 — Group 12</title>
<style>
@font-face{{font-family:SG;src:url(fonts/space-grotesk-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:SG;src:url(fonts/space-grotesk-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:SG;src:url(fonts/space-grotesk-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:'JetBrains Mono';src:url(fonts/jetbrains-mono-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:'JetBrains Mono';src:url(fonts/jetbrains-mono-latin-600-normal.woff2);font-weight:600}}
@page{{size:594mm 841mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:594mm;height:841mm}}
body{{font-family:Inter;font-size:15pt;line-height:1.36;color:#1c2333;background:#f5f6fa;-webkit-print-color-adjust:exact;print-color-adjust:exact;overflow:hidden;display:flex;flex-direction:column}}
.hdr{{background:#101b3b;color:#fff;padding:11mm 16mm 8mm;display:grid;grid-template-columns:1.45fr 1fr;gap:12mm;align-items:end}}
.kick{{font-family:SG;font-weight:600;letter-spacing:.14em;font-size:13pt;color:#9fb0f5}}
h1{{font-family:SG;font-weight:600;font-size:56pt;line-height:1.03;margin:3mm 0 3mm;letter-spacing:-.01em}}
.auth{{font-size:15pt;color:#fff;font-weight:500;margin-bottom:2mm}}
.sub{{font-size:14.5pt;color:#d5dbef;line-height:1.38}} .sub b{{color:#ffb38f}}
.kpis{{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm}}
.kpi{{border-top:1.8mm solid #fd7a3b;padding-top:2.5mm}} .kpi.g{{border-color:#5ce1a2}}
.kpi b{{font-family:SG;font-weight:600;font-size:44pt;line-height:1}}
.kpi span{{display:block;font-size:14pt;color:#d5dbef;margin-top:1.5mm;line-height:1.3}}
.def{{grid-column:1/-1;font-size:13pt;color:#d5dbef;border-top:.3mm solid #2f3a5f;padding-top:2.5mm;margin-top:1mm;line-height:1.35}} .def b{{color:#fff}}
.rqs{{display:grid;grid-template-columns:repeat(5,1fr);gap:4mm;padding:5mm 16mm 0}}
.rq{{background:#fff;border:.35mm solid #dfe3ee;border-left:1.6mm solid #274aca;border-radius:2.5mm;padding:2.6mm 3.2mm;display:flex;flex-direction:column;gap:1.2mm}}
.rq b{{font-family:SG;color:#fff;background:#274aca;border-radius:1.3mm;padding:.2mm 1.8mm;font-size:12pt;margin-right:2mm}}
.rq .q{{font-family:SG;font-weight:600;font-size:14pt}}
.rq p{{font-size:14pt;line-height:1.3;margin:0}} .rq i{{font-style:normal;font-family:SG;font-weight:700;color:#274aca;font-size:12pt;margin-top:auto}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;padding:5mm 16mm 5mm;flex:1;min-height:0;align-content:stretch}}
.card{{background:#fff;border-radius:3mm;padding:4.5mm 5mm;border:0.35mm solid #e3e6ee;border-top:1.4mm solid #274aca;display:flex;flex-direction:column}}
.s2{{grid-column:span 2}}
h2{{font-family:SG;font-weight:600;font-size:21pt;line-height:1.14;margin-bottom:2mm}}
.lab{{font-family:SG;font-weight:700;letter-spacing:.1em;font-size:11.5pt;color:#5a6377;margin-bottom:1.4mm;display:flex;justify-content:space-between;align-items:center;gap:2mm}}
.tags{{white-space:nowrap}} .tags em{{font-style:normal;font-family:SG;font-weight:700;letter-spacing:0;background:#274aca;color:#fff;border-radius:1.3mm;padding:.2mm 1.6mm;margin-left:1mm;font-size:11pt}}
p{{margin-bottom:1.8mm}} p:last-child{{margin-bottom:0}}
.small{{font-size:14pt;line-height:1.36}}
code{{font-family:'JetBrains Mono';font-size:12pt;background:#eef0f7;border-radius:1mm;padding:0 1mm}}
table{{border-collapse:collapse;width:100%;font-size:14pt;margin:1mm 0 2.5mm}}
th{{text-align:left;font-weight:600;color:#5a6377;font-size:12pt;border-bottom:.45mm solid #1c2333;padding:.9mm 1.4mm}}
td{{padding:1.1mm 1.4mm;border-bottom:.25mm solid #e3e6ee;vertical-align:top}}
td.r,th.r{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
tr.hl td{{background:#eef1fd;font-weight:600}} tr.ref td{{font-size:12.5pt;color:#5a6377;font-style:italic}}
.ok{{color:#00875f;font-weight:700}} .no{{color:#c23925;font-weight:700}} .red{{color:#c23925}}
ol.steps{{padding-left:6mm;margin:1mm 0 2mm;font-size:14pt}} ol.steps li{{margin-bottom:1.3mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;align-items:start}}
.fig{{margin:.5mm 0 1.5mm}}
.cap{{font-size:13pt;color:#5a6377;line-height:1.3}}
.callout{{background:#fdf0ec;border-left:1.2mm solid #c23925;padding:2.4mm 3.2mm;border-radius:1.3mm;font-size:14.5pt;margin-top:auto}}
.callout.b{{background:#eef1fd;border-color:#274aca}}
.card.rec{{background:#101b3b;color:#fff;border-color:#101b3b;border-top-color:#5ce1a2}}
.card.rec .lab{{color:#9fb0f5}} .card.rec h2{{font-size:23pt}}
ol.recl{{padding-left:6mm;font-size:14.5pt;margin-bottom:2.5mm}} ol.recl li{{margin-bottom:2mm}} ol.recl b{{color:#ffb38f}}
.succ{{font-size:14pt;background:#1d2a52;border-radius:2mm;padding:2.5mm 3mm}} .succ b{{color:#5ce1a2}}
.whatif{{background:#fff;border-radius:2mm;padding:2.5mm}}
.card.lim{{border-top-color:#c23925}} ul.lim{{list-style:none;font-size:14pt}} ul.lim li{{margin-bottom:1.6mm;padding-left:4mm;text-indent:-4mm}} ul.lim li:before{{content:"• ";color:#c23925}}

.code{{display:flex;gap:4mm;align-items:center;margin-top:auto;padding-top:3mm;border-top:.3mm solid #e3e6ee}} .qr{{width:30mm;flex:none}}
ol.ref{{padding-left:6mm;font-size:12pt;line-height:1.3;color:#3b4257;margin-top:1mm}} ol.ref li{{margin-bottom:1mm}}
</style></head><body>
<div class="hdr"><div>
<div class="kick">02269 PROCESS MINING · DTU · GROUP 12 · CASE: NYKREDIT PROPERTY VALUATION</div>
<h1>Two queues, not the valuation, decide Time-to-Yes</h1>
<div class="auth">Kate O'Reilly · Birgir Snær Ingason · Lukas Alexander Hjortenfeldt · Nuzhat Zahan · Marc Estañol Altadill</div>
<div class="sub">Object-centric process mining of 202,833 events (12,367 loans, 15,078 valuations, Jan 2024 – Apr 2025) with pm4py and Celonis. <b>Synthetic but representative data provided by Nykredit.</b></div></div>
<div class="kpis">
<div class="kpi"><b>6%</b><span>of loans meet the 25-day target (median 41.8 d)</span></div>
<div class="kpi"><b>61%</b><span>of all waiting sits in two queues</span></div>
<div class="kpi g"><b>79%</b><span>on target if both are fixed (upper bound)</span></div>
<div class="def"><b>Time-to-Yes</b> = calendar days from financing request to loan recommendation, per loan. <b>25 days</b> is Nykredit's own target.</div>
</div></div>
<div class="rqs">{rqs}</div>
<div class="grid">
{"".join(C)}
</div>
</body></html>'''
open('poster/poster.html','w').write(html)
