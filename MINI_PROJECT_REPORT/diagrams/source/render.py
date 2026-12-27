from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
D=Path(__file__).resolve().parent
if D.name=='work':D=D.parent/'diagrams'/'source'
def fig(name,rows,links,kind='flowchart'):
 global im,c,coords,nodes,mer
 nodes={};coords={};mer=['flowchart TB']
 h=rows[-1][0]+150
 im=Image.new('RGB',(1800,h),'white');c=ImageDraw.Draw(im)
 for y,items in rows:
  for key,x,w,t,s in items:
   coords[key]=(x,y,w,108 if s!='er' else 176);nodes[key]=(t,s)
   l,r={'use':('([','])'),'store':('[(', ')]'),'p':('(',')')}.get(s,('[',']'))
   mer.append(f'  {key}{l}"{t.replace("|","<br/>")}"{r}')
 def label(x,y,t,size,bold=False,ink='#142f48',bg=False):
  font=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'arial')+'.ttf',size)
  if bg:c.rectangle(c.textbbox((x,y),t,font=font,anchor='mm'),fill='white')
  c.text((x,y),t,font=font,anchor='mm',fill=ink)
 for a,b,t,*args in links:
  x,y,w,v=coords[a];u,z,m,n=coords[b]
  mer.append('  '+a+(' --- ' if kind=='use' else ' --> ')+('|"'+t+'"| ' if t else '')+b)
  if y==z:
   sign=1 if u>x else -1;pts=[(x+sign*w//2,y),(u-sign*m//2,z)]
  elif kind=='use':pts=[(x+w//2,y),(u-m//2,z)]
  else:
   sig=1 if z>y else -1;start=(x,y+sig*v//2);end=(u,z-sig*n//2);mid=(start[1]+end[1])//2
   pts=[start,end] if x==u else [start,(x,mid),(u,mid),end]
  c.line(pts,fill='#385971',width=5)
  X,Y=pts[-1];dx=X-pts[-2][0];dy=Y-pts[-2][1];l=math.hypot(dx,dy);dx/=l;dy/=l
  if kind!='use':c.polygon([(X,Y),(X-22*dx+11*dy,Y-22*dy-11*dx),(X-22*dx-11*dy,Y-22*dy+11*dx)],fill='#385971')
  if t:label(*((args[0]) if args else ((x+u)//2,(y+z)//2)),t,28,False,'#194c57',True)
 for k,(x,y,w,h) in coords.items():
  t,s=nodes[k];box=(x-w//2,y-h//2,x+w//2,y+h//2)
  c.rounded_rectangle(box,radius={'use':54,'p':24}.get(s,3),fill={'store':'#d9f1eb','ext':'#203e59','er':'#edf4f9'}.get(s,'#edf5fa'),outline='#256278',width=4)
  if s=='store':
   for off in (-1,1):c.line((x+off*(w//2-14),y-53,x+off*(w//2-14),y+53),fill='#256278',width=3)
  lines=t.split('|')
  for i,line in enumerate(lines):
   size=38 if i==0 else 35
   while ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',size).getlength(line)>w-45:size-=1
   label(x,y+(i-(len(lines)-1)/2)*42,line,size,i==0,'white' if s=='ext' else '#16384b')
 im.save(D.parent/(name+'.png'),dpi=(300,300))
 (D/(name+'.mmd')).write_text('\n'.join(mer),encoding='utf8')
def row(y,*vals):
 a=len(vals);return (y,[(k,int(1800*(i+.5)/a),{1:940,2:760,3:550}[a],t,s) for i,(k,t,s) in enumerate(vals)])
fig('01_architecture',[
row(90,('A','FIR mirror and donor|Station polygons and anchors','ext'),('B','OpenStreetMap|OSRM road services','ext')),
row(295,('C','TypeScript ETL|DuckDB, Turf and H3','p'),('D','Travel matrices|Routes and coverage masks','p')),
row(510,('E','Neo4j GDS|Compiled graph','store'),('F','Parquet and JSON|Local snapshots','store'),('G','Catalyst storage plan|Data Store, Stratus, NoSQL','store')),
row(745,('H','Static export|Public files and offline cache','p'),('I','Node.js functions|Local or Catalyst adapter','p')),
row(980,('J','Next.js and React client|Maps, graph, patrol and briefs','p')),row(1190,('K','Analyst or shift planner','ext'))],
[('A','C',''),('B','D',''),('C','E',''),('C','F',''),('D','F',''),('C','G',''),('E','H',''),('F','H',''),('F','I',''),('G','I',''),('H','J','assets'),('I','J','API results'),('J','K','views')])
fig('02_workflow',[row(90,('A','Select a station, alert or corridor','ext')),row(310,('B','Inspect weekly counts and map cells|Check time and location provenance','p')),row(550,('C','Re-rank similar cases|Inspect graph evidence separately','p')),row(790,('D','Choose response budget and reserve|Select optimization mode','p')),row(1040,('E','Live request|Validate returned deployment','p'),('F','Stored plan|Use available fixture','store')),row(1280,('G','Score posts and replay calls|Compare response, misses and equity','p')),row(1500,('H','Review station brief and case backlog','ext'))],[('A','B',''),('B','C',''),('C','D',''),('D','E','API configured'),('D','F','offline'),('E','F','failure'),('E','G','valid'),('F','G',''),('G','H','')])
fig('04_context',[row(90,('A','Data publishers','ext'),('B','Road routing service','ext')),row(390,('C','0   NETRA|Preparation and decision support','p')),row(710,('D','Analyst or planner','ext'),('E','Reviewing officer','ext'))],[('A','C','FIRs, donor and boundaries'),('B','C','durations and geometry'),('D','C','filters and placements'),('C','E','charts, rankings and plans')])
fig('05_data_flow',[row(85,('A','Archive and references','ext'),('B','OSRM','ext')),row(310,('C','1   Clean and locate','p'),('D','2   Compile road costs','p')),row(550,('E','D1   Incident tables','store'),('F','D2   Matrix and masks','store')),row(805,('G','3   Fit and aggregate','p'),('H','4   Plan and replay','p')),row(1060,('I','D3   View snapshots','store'),('J','5   Render and compare','p')),row(1300,('K','Analyst','ext'),('L','Reviewer','ext'))],[('A','C','source rows'),('B','D','travel times'),('C','E','typed records'),('D','F','road costs'),('E','G','counts and features'),('F','H','reachability'),('G','H','demand'),('G','I','alerts, graph and briefs'),('H','J','scores and dispatches'),('I','J','views'),('K','J','filters'),('J','L','maps and comparisons')])
fig('03_use_cases',[(y,[(k,1260,960,t,'use')]+([(actor,295,515,role,'ext')] if actor else [])) for y,k,t,actor,role in [(85,'A','Inspect alerts and map cells','',''),(250,'B','Compare signatures and paths','X','Analyst'),(415,'C','Review cyber aggregates','',''),(610,'D','Place units and set reserve','',''),(775,'E','Optimize and replay a shift','Y','Patrol planner'),(940,'F','Compare coverage and equity','',''),(1135,'G','Read workload and case stages','',''),(1300,'H','Ask supported station questions','Z','Station reviewer'),(1465,'I','Inspect linked review extracts','','')]],[(a,b,'') for a,bs in [('X','ABC'),('Y','DEF'),('Z','GHI')] for b in bs],'use')
fig('06_analytics',[row(90,('A','FIRs, donor profiles and geographic references','ext')),row(315,('B','Resolve units and locations|Retain sampling origin and cutoff flags','p')),row(550,('C','Weekly series|Zero-fill and stratify','p'),('D','MO features|Encode 64 positions','p'),('E','Corridor demand|Weight and group cells','p')),row(810,('F','EWMA and counts|Compute upper limit','p'),('G','Component cosine|Separate GDS analysis','p'),('H','Road coverage|Greedy search and swaps','p')),row(1070,('I','Gate and rank alerts','store'),('J','Matches and graph','store'),('K','Deployment and replay','store')),row(1310,('L','Review explanations, evidence and trade-offs','ext'))],[('A','B',''),('B','C','registrations'),('B','D',''),('B','E','estimated hours'),('C','F','history'),('D','G','vectors'),('E','H','cell weights'),('F','I','exceedances'),('G','J','scores and edges'),('H','K','posts'),('I','L',''),('J','L',''),('K','L','')])
fig('07_entities',[row(125,('A','Stations|station_code* • station_name|coverage • police_division','er')),row(480,('B','Incidents|incident_id* • station_code|registered_on • crime_head','er'),('C','WeeklyBaselines|baseline_id* • station_code|station_key • week_start','er'),('D','JusticeFlow|flow_id* • station_code|stage • record_count','er')),row(810,('E','Alerts|alert_id* • station_code|crime_head • iso_week','er')),(1140,[(a,355 if a=='F' else 1445,685,b,d) for a,b,d in [('F','DistrictContext|district_id* • population|urban_share_pct','er'),('G','StateDistrictOutlook|district_id* • risk_score|forecast_expected','er')]])],[('A','B','1 to many'),('A','C','1 to many'),('A','D','1 to many'),('C','E','station, head and week'),('F','G','1 to 1')])

