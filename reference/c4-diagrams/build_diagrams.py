from pathlib import Path
from xml.sax.saxutils import escape
import cairosvg

OUT=Path(__file__).resolve().parent
W,H=2400,1430
C={'ink':'#172B43','muted':'#455B70','line':'#476681','blue':'#E8F1FD','blueborder':'#336DAA','person':'#E8F5F2','personborder':'#367A71','ext':'#F1F3F6','extborder':'#7A8999','store':'#EEF1FC','storeborder':'#596DA7','restricted':'#A23D38','exec':'#FFF3DF','execborder':'#AE7435','paper':'#FFFFFF'}
class Diagram:
 def __init__(self,title,sub):
  self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">',f'<title>{escape(title)}</title>', '<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto-start-reverse" markerUnits="strokeWidth"><path d="M0 0 L9 4.5 L0 9Z" fill="#476681"/></marker><marker id="redarrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto-start-reverse" markerUnits="strokeWidth"><path d="M0 0 L9 4.5 L0 9Z" fill="#A23D38"/></marker></defs>']
  self.edges=[]; self.nodes=[]; self.rect(0,0,W,H,'#FFFFFF','none',0,0)
  self.text(48,55,title,37,700); self.text(48,96,sub,21,400,C['muted']); self.text(2350,52,'HLD v0.2  /  06 DEC 2026',19,700,anchor='end'); self.text(2350,84,'Owner: Engineering lead (proposed)',17,400,C['muted'],anchor='end')
  self.path([(48,121),(2352,121)],False,False,False,'#DCE4EB',2)
 def rect(self,x,y,w,h,fill,stroke,rx=12,sw=2,dash=''):
  self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {("stroke-dasharray=\""+dash+"\"") if dash else ""}/>')
 def text(self,x,y,t,size=18,weight=400,fill=None,anchor='start'):
  self.s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill or C["ink"]}" text-anchor="{anchor}">{escape(t)}</text>')
 def path(self,pts,arrow=True,dash=False,both=False,color=None,sw=2.7):
  cl=color or C['line']; m='redarrow' if cl==C['restricted'] else 'arrow'
  self.s.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{cl}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" '+('stroke-dasharray="10 7" ' if dash else '')+(f'marker-end="url(#{m})" ' if arrow else '')+(f'marker-start="url(#{m})" ' if both else '')+'/>')
 def label(self,x,y,lines,red=False,anchor='middle',size=17):
  # opaque label background; measure with same font used in SVG
  from PIL import ImageFont
  f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
  width=max(f.getlength(i) for i in lines)+18; height=len(lines)*23+8
  left=x-width/2 if anchor=='middle' else x-9
  self.rect(left,y-18,width,height,'#FFFFFF','none',5,0)
  for k,t in enumerate(lines): self.text(x,y+k*23,t,size,500,C['restricted'] if red else C['muted'],anchor)
 def node(self,id,x,y,w,h,title,kind,desc,tech=None):
  self.nodes.append((id,title,kind,desc,tech))
  k={'Person':'person','Person group':'person','Software system (external)':'ext','Software system':'blue','Container':'blue','Data store':'store','Execution container':'exec'}[kind]
  border=C[k+'border'] if k!='blue' else C['blueborder']; fill=C[k]
  self.rect(x,y,w,h,fill,border,13,2.4)
  if kind=='Data store':
   # a database glyph distinct from runtime applications; main rectangle keeps text readable
   self.s.append(f'<ellipse cx="{x+w-27}" cy="{y+21}" rx="12" ry="5" fill="none" stroke="{border}" stroke-width="1.8"/><path d="M{x+w-39} {y+21} V{y+37} Q{x+w-27} {y+47} {x+w-15} {y+37} V{y+21}" fill="none" stroke="{border}" stroke-width="1.8"/>')
  self.text(x+17,y+27,(id+'  ·  ' if id.startswith('CT') else '')+kind.upper(),14,700,border)
  titles=title.split('\n'); yy=y+58
  for t in titles:
   from PIL import ImageFont
   sz=25
   while ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sz).getlength(t)>w-34: sz-=1
   self.text(x+17,yy,t,sz,700); yy+=30
  if tech: self.text(x+17,yy+1,tech,17,600,border); yy+=29
  for t in desc:
   sz=18
   while ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',sz).getlength(t)>w-34: sz-=1
   self.text(x+17,yy,t,sz,400); yy+=26
  assert yy-26<=y+h-8,(id,yy,y+h)
 def edge(self,a,b,pts,lines,x,y,async_=False,restricted=False,both=False,anchor='middle',size=17):
  self.edges.append((a,b,' / '.join(lines),async_,restricted,both)); self.path(pts,True,async_,both,C['restricted'] if restricted else None); self.label(x,y,lines,restricted,anchor,size)
 def notes(self,lines,top=1230):
  self.rect(48,top,2304,126,'#F6F8FB','#D4DFE8',9,1.5)
  for i,t in enumerate(lines): self.text(66,top+28+i*26,t,17,400,C['muted'])
 def legend(self,y=1386):
  x=48
  for name,k in [('People','person'),('Libotix','blue'),('External system','ext'),('Data store','store'),('Execution boundary','exec')]:
   self.rect(x,y-16,22,18,C[k],C[k+'border'],3,1.5); self.text(x+32,y,name,16,500); x+= {'People':145,'Libotix':140,'External system':215,'Data store':160,'Execution boundary':245}[name]
  self.path([(x,y-5),(x+55,y-5)],True); self.text(x+67,y,'Sync / direct',16); x+=215
  self.path([(x,y-5),(x+55,y-5)],True,True); self.text(x+67,y,'Async / event',16); x+=225
  self.path([(x,y-5),(x+55,y-5)],True,False,False,C['restricted']); self.text(x+67,y,'Sensitive / vendor path (see notes)',16)
 def save(self,name):
  self.s.append('</svg>'); data='\n'.join(self.s); (OUT/(name+'.svg')).write_text(data)
  cairosvg.svg2png(bytestring=data.encode(),write_to=str(OUT/(name+'.png')),output_width=3600,output_height=2145)
  # Mermaid alternative is generated from same logical graph; layout differs from SVG.
  def q(t): return t.replace('"',"'").replace('\n','<br/>')
  l=['%% '+name+' — HLD v0.2; proposed; rendered SVG is authoritative layout.','flowchart LR']
  def nline(n,indent='    '):
   id,title,kind,desc,tech=n
   label=q(title+'<br/>['+kind+']'+('<br/>'+tech if tech else '')+'<br/>'+'<br/>'.join(desc)); k=id.replace('-','_'); shape=('[("'+label+'")]') if kind=='Data store' else ('["'+label+'"]'); return indent+k+shape
  outside=[n for n in self.nodes if not n[0].startswith('CT-')]
  inside=[n for n in self.nodes if n[0].startswith('CT-')]
  l.extend(nline(n) for n in outside)
  if inside:
   l.append('    subgraph libotix_boundary["Libotix system boundary"]'); l.extend(nline(n,'        ') for n in inside); l.append('    end')
  for a,b,t,d,r,bi in self.edges:
   op=('<-.->' if bi else '-.->') if d else ('<-->' if bi else '-->'); l.append(f'    {a.replace("-","_")} {op}|"{q(t)}"| {b.replace("-","_")}')
  l.extend(['    classDef person fill:#E8F5F2,stroke:#367A71,color:#172B43','    classDef external fill:#F1F3F6,stroke:#7A8999,color:#172B43','    classDef system fill:#E8F1FD,stroke:#336DAA,color:#172B43','    classDef data fill:#EEF1FC,stroke:#596DA7,color:#172B43','    classDef execution fill:#FFF3DF,stroke:#AE7435,color:#172B43'])
  for id,title,kind,desc,tech in self.nodes:
   cls={'Person':'person','Person group':'person','Software system (external)':'external','Software system':'system','Container':'system','Data store':'data','Execution container':'execution'}[kind]; l.append(f'    class {id.replace("-","_")} {cls}')
  for idx,(a,b,t,d,r,bi) in enumerate(self.edges):
   if r: l.append(f'    linkStyle {idx} stroke:#A23D38,color:#A23D38')
  (OUT/(name+'.mmd')).write_text('\n'.join(l)+'\n')

# Same external/actor coordinates for both C4 levels.
def actors(d):
 d.node('people',48,230,350,218,'Engineering users','Person group',['Software engineer · investigates','Reviewer · records decisions','Repository owner · grants access','Engineering lead · reviews usage'])
 d.node('operator',48,510,350,132,'Operator','Person',['Monitors health, limits and','approved deletion.'])
 d.node('tester',48,790,350,132,'Tester','Person',['Supplies labeled fixtures;','evaluates outcomes.'])
def external(d):
 d.node('identity',1920,220,430,132,'GitHub identity','Software system (external)',['Authenticates the user identity;','does not grant repository access.'])
 d.node('github',1920,465,430,150,'GitHub / GitHub Actions','Software system (external)',['Provides CI events, logs and','read-only source revisions.'])
 d.node('model',1920,725,430,145,'Approved model provider','Software system (external)',['Returns structured AI proposals','and usage; provider TBD.'])
 d.node('registry',1920,985,430,132,'Approved package registry','Software system (external)',['Supplies pinned public wheels;','e.g., PyPI (not yet approved).'])

# LEVEL 1: actors and software systems only.
d=Diagram('C4 Level 1  |  Libotix system context','Audience: product, business, security and new joiners  ·  Question: who uses Libotix, and what external systems does it depend on?')
actors(d); external(d)
d.node('libotix',835,390,700,465,'LIBOTIX','Software system',['Investigates CI failures across repositories.','Tests proposed causes in controlled experiments.','Identifies supported shared and alternative factors.','Verifies proposed recovery within tested scope.','Reports unresolved findings and supporting evidence.','Keeps engineers in control: no remote code writes.'])
d.edge('people','libotix',[(398,330),(600,330),(600,480),(835,480)],['Connects repositories; starts cases','reviews evidence and exports (HTTPS)'],608,290,size=17)
d.edge('operator','libotix',[(398,575),(835,575)],['Monitors health; manages limits','and approved deletion'],610,550)
d.edge('tester','libotix',[(398,855),(650,855),(650,750),(835,750)],['Supplies fixtures and evaluates','outcomes (interface TBD)'],625,897)
d.edge('libotix','identity',[(1535,435),(1730,435),(1730,286),(1920,286)],['Authenticates users via OAuth','[C/R] HTTPS'],1745,393,restricted=True)
d.edge('github','libotix',[(1920,500),(1535,500)],['Delivers signed CI events','[C] HTTPS'],1725,471,async_=True,restricted=True)
d.edge('libotix','github',[(1535,575),(1920,575)],['Reads authorized CI and source','[C/R] HTTPS; read-only'],1730,550,restricted=True)
d.edge('libotix','model',[(1535,730),(1730,730),(1730,795),(1920,795)],['Requests bounded reasoning','[C] HTTPS; gated egress'],1735,684,restricted=True)
d.edge('libotix','registry',[(1535,815),(1650,815),(1650,1050),(1920,1050)],['Acquires pinned public wheels','[P] HTTPS'],1780,1000)
d.notes(['Data tags: [P] Public; [C] Confidential; [R] Restricted credential material only on authorized identity/source exchanges. No secrets sent to models.', 'Red links mark sensitive or vendor-bound exchanges, not permissions. One deployment region proposed; provider regions, retention and egress approval are unresolved.', 'Libotix only admits invited, authorized public or purpose-built repositories. Private/secret-bearing workloads remain gated. No production remediation.', 'Engineering users are grouped for readability; the four roles retain distinct permissions. Tester evaluation entry point is not yet specified.'])
d.legend(); d.save('LIBOTIX_C4_L1_Context')

# LEVEL 2: same actors/systems; six runtime containers, no internal module boxes.
d=Diagram('C4 Level 2  |  Libotix container architecture','Audience: engineers, architects and operators  ·  Question: how do the six runtime containers deliver the five core user flows?')
actors(d); external(d)
d.rect(460,150,1280,1050,'#F9FBFD','#9DB0C3',18,2,'9 6'); d.text(480,178,'LIBOTIX SYSTEM BOUNDARY',17,700,C['blueborder'])
d.node('CT-01',485,245,275,172,'Browser Application','Container',['Connect, inspect, review','and export cases.'],'React + TypeScript')
d.node('CT-02',870,245,320,195,'Application API','Container',['Auth, intake, case admission,','review, progress and export.'],'Python / FastAPI')
d.node('CT-04',1320,245,360,195,'Relational Store','Data store',['Canonical records, durable queue,','budgets, policies and events.'],'PostgreSQL')
d.node('CT-05',870,660,320,190,'Artifact Store','Data store',['Private logs, snapshots, wheels,','test evidence and patches.'],'S3-compatible object API')
d.node('CT-03',1320,660,360,195,'Investigation Worker','Container',['Evidence, AI Gateway, experiments,','verification, recovery and reports.'],'Python · separate process')
d.node('CT-06',1320,1030,360,150,'Execution Supervisor','Execution container',['Runs isolated tests; captures facts.'],'Dedicated Linux / gVisor*')
# actor and browser relationships
# browser lines separated by purpose to make live progress explicit
# put labels over gap above/under connection instead of obscuring endpoints
d.edge('people','CT-01',[(398,331),(485,331)],['Uses web UI','HTTPS'],441,283,size=13)
d.edge('CT-01','CT-02',[(760,288),(870,288)],['Submits / reads','HTTPS REST'],815,232,size=12)
d.edge('CT-02','CT-01',[(870,382),(760,382)],['Streams status','SSE / poll'],815,349,size=12,async_=True)
d.edge('operator','CT-02',[(398,575),(810,575),(810,425),(870,425)],['Reads sanitized health; manages limits/deletion','HTTPS API [C]'],602,520,size=16)
d.edge('tester','CT-03',[(398,855),(1220,855),(1220,820),(1320,820)],['Supplies fixtures / starts evaluations','Controlled tester tooling; interface TBD'],810,909,size=16)
# internal links: direct DB/objects plus durable claim, no broker
# labels occupy white gutters, not nodes
d.edge('CT-02','CT-04',[(1190,329),(1320,329)],['Writes / reads','SQL over TLS'],1255,284,size=15)
d.edge('CT-03','CT-04',[(1500,660),(1500,440)],['Claims durable Operations;','commits findings and usage','PostgreSQL / TLS'],1500,574,size=15,async_=True)
d.edge('CT-02','CT-05',[(1030,440),(1030,660)],['Reads / streams artifacts','HTTPS object API'],1030,592,size=16)
d.edge('CT-03','CT-05',[(1320,740),(1190,740)],['Stages / reads','HTTPS objects'],1255,701,size=13)
d.edge('CT-03','CT-06',[(1490,855),(1490,1030)],['Dispatches manifest; gets receipt/status','Private mTLS HTTPS; cancel / result'],1490,934,size=16,async_=True,both=True)
# external routes in top and right lanes. API handles identity and signed intake.
d.edge('CT-02','identity',[(960,245),(960,190),(1840,190),(1840,270),(1920,270)],['Authenticates via OAuth [C/R] · HTTPS'],1430,184,restricted=True,size=16)
d.edge('github','CT-02',[(1920,490),(1790,490),(1790,222),(1110,222),(1110,245)],['Delivers signed CI events [C] · HTTPS webhook'],1440,216,async_=True,restricted=True,size=16)
d.edge('CT-02','github',[(1155,440),(1155,535),(1920,535)],['Rechecks grants / freshness [C/R]','HTTPS; read-only'],1320,495,restricted=True,size=15)
d.edge('CT-03','github',[(1680,680),(1770,680),(1770,566),(1920,566)],['Reads logs / revisions','[C/R] HTTPS; read-only'],1815,636,restricted=True,size=15)
d.edge('CT-03','model',[(1680,755),(1920,755)],['Requests reasoning [C]','HTTPS; gated'],1800,727,restricted=True,size=15)
d.edge('CT-03','registry',[(1680,825),(1810,825),(1810,1051),(1920,1051)],['Fetches pinned wheels','[P] HTTPS'],1820,948,size=15)
d.notes(['[C/R] credentials restricted to authorized source/identity exchanges; [C] confidential data; [P] public inputs. Internal application, store and execution links carry case data [C].', 'PostgreSQL queue is not a separate container. AI Gateway is inside CT-03, not a seventh runtime. SSE sends committed progress, not raw model output.', '*gVisor is a candidate pending isolation tests. CT-06 runs on a separate host; no sandbox internet, secrets, shared writable state or direct data-store access.', 'Provider down: CT-03 writes unresolved/partial report after bounded retries. Queue full: CT-02 returns capacity/queued state. OAuth includes browser redirect; region/vendor TBD.'])
d.legend(); d.save('LIBOTIX_C4_L2_Containers')
