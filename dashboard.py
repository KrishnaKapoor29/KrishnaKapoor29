"""Generate a self-contained profile graphic from GitHub GraphQL."""

import json, os, math, collections, urllib.request

from datetime import datetime, timezone, date

from pathlib import Path

from html import escape

from xml.etree import ElementTree



query = """

query($after:String) {

  user(login:"KrishnaKapoor29") {



    contributionsCollection {

      totalCommitContributions

      contributionCalendar {totalContributions weeks {contributionDays {date contributionCount}}}

    }

    repositories(first:50,after:$after,privacy:PUBLIC,ownerAffiliations:[OWNER],isFork:false) {

      pageInfo {hasNextPage endCursor}

      nodes {languages(first:100) {

        totalSize edges {size node {name color}}

      }}

    }

  }

}

"""

repos, cursor = [], None

while True:

    request = urllib.request.Request('https://api.github.com/graphql',

        json.dumps(dict(query=query,variables=dict(after=cursor))).encode(),

        {'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})

    with urllib.request.urlopen(request,timeout=40) as response:

        data=json.load(response)

    if data.get('errors'):

        raise RuntimeError([e['message'] for e in data['errors']])

    user=data['data']['user']

    page=user['repositories']

    repos.extend(page['nodes'])

    if not page['pageInfo']['hasNextPage']:

        break

    cursor=page['pageInfo']['endCursor']



languages=collections.Counter()

colors={}

for repo in repos:

    for edge in repo['languages']['edges']:

        name=edge['node']['name']

        languages[name]+=edge['size']

        colors[name]=edge['node']['color'] or '#93acca'

total=sum(r['languages']['totalSize'] for r in repos)

activity=user['contributionsCollection']

calendar=activity['contributionCalendar']

weeks=calendar['weeks']

days=[day for week in weeks for day in week['contributionDays']]

counts=[d['contributionCount'] for d in days]

if not total or len(days)<350 or sum(counts)!=calendar['totalContributions']:

    raise ValueError("Incomplete GitHub statistics")

print(len(repos),'repositories,',len(days),'days,',sum(counts),'contributions')

a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 1000" width="1120" height="1000"><title>Krishna Kapoor | Embedded systems portfolio</title><defs><pattern id="dots" width="19" height="19" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#203243"/></pattern></defs>']

add=a.append

mint='#61edbd';blue='#74b9ff';gray='#acbed0';white='#f2f7ff'

def rect(x,y,w,h,c,r=0):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

def t(x,y,s,n=16,c=white,b=400,m=False):

 f='Consolas,monospace' if m else 'Arial,Helvetica,sans-serif'

 add(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{n}" font-weight="{b}" fill="{c}">{escape(s)}</text>')

def path(d,c,w=1):add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')

rect(0,0,1120,1000,'#0b131e',21)

rect(596,7,516,247,'url(#dots)',16)

rect(38,34,10,10,mint,5);t(59,45,'AVAILABLE FOR ROLES + FREELANCE',15,mint,600,True)

t(35,112,'Krishna Kapoor',58,white,700)

t(38,153,'Embedded Systems Engineer',29,blue,600)

t(39,192,'STM32   /   ESP32   /   FreeRTOS   /   Python',18,gray,400,True)

t(39,228,'Bengaluru, India',17,gray)

for i in range(4):

 add(f'<g transform="translate(858 131) rotate({90*i})">')

 for j in range(11):

  x=(j-5)*11;end=97+(j%3)*9

  if i%2: end+=30+(j%4)*18

  dx=(j-5)*6

  path(f'M{x} -73 V-85 l{dx} {-abs(dx)} V{-end}',('#226452' if j%3 else '#295378'),1.6)

  rect(x+dx-2,-end-2,4,4,mint if j%3 else blue,2)

  rect(x-2,-80,5,15,'#819aaa',1)

 add('</g>')

rect(790,63,136,136,'#405161',10);rect(792,65,132,132,'#152738',9);rect(801,74,114,114,'#0b1724',5)

rect(810,83,6,6,mint,3)

t(817,129,'STM32',26,white,700,True);t(818,152,'F446RE',18,mint,500,True)



for y in (254,370,632):

    rect(36,y,1048,1,'#2a3b4c')

metrics=[('Public non-forks',len(repos)),('Languages',len(languages)),('Active days',sum(bool(n) for n in counts)),

         ('Peak daily count',max(counts)),('Contributions · year',sum(counts))]

for i,(label,value) in enumerate(metrics):

    x=39+i*210

    t(x,307,f'{value:,}',35,mint if i==4 else white,700)

    t(x,340,label,18,gray)

t(39,416,'Languages by code size',24,white,700)

top=languages.most_common(5)

other=total-sum(v for _,v in top)

if other: top.append(('Other',other))

x=39

for i,(name,size) in enumerate(top):

    width=480*size/total

    color=colors.get(name,gray)

    rect(round(x,2),442,round(width,2),14,color)

    x+=width

    lx=39+(i%2)*251

    ly=499+(i//2)*42

    rect(lx,ly-13,12,12,color,6)

    pct=100*size/total

    t(lx+20,ly,name,17)

    t(lx+151,ly,f'{pct:.1f}%' if pct>=0.1 else '<0.1%',17,gray,400,True)

rect(551,398,1,203,'#2a3b4c')

t(587,416,'Coding activity',24,white,700)

t(929,415,'LAST 12 WEEKS',16,gray,500,True)

values=[sum(d['contributionCount'] for d in week['contributionDays']) for week in weeks[-12:]]

for i,value in enumerate(values):

    height=round(82*math.log1p(value)/math.log1p(max(1,max(values))))

    x=590+41*i

    rect(x,548-height,27,height+3,mint if value else '#354960',2)

    if value:t(x,539-height,str(value),14,gray,500,True)

t(587,583,f"{sum(counts[-30:])} contributions in 30 days",18,blue,600)

t(587,610,f"{activity['totalCommitContributions']} commits  ·  {sum(bool(n) for n in counts)} active days this year".replace('this year','in 12 months'),16,gray)

t(39,677,'3D contribution calendar',25,white,700)

t(750,676,days[0]['date']+'   →   '+days[-1]['date'],18,gray,400,True)

def face(x,y,points,color):

    coords=' '.join(f'{x+dx},{y+dy}' for dx,dy in points)

    add(f'<polygon points="{coords}" fill="{color}"/>')

last=None

for i,week in enumerate(weeks):

    for d in week['contributionDays']:

        day=date.fromisoformat(d['date'])

        j=day.isoweekday()%7

        n=d['contributionCount']

        x=161+17*i-17*j

        y=759+2.35*i+6*j

        if day.day<=7 and j==0 and i<52 and (last is None or i-last>=4):

            t(x-10,y-52,day.strftime('%b'),15,gray)

            last=i

        h=3+round(46*math.log1p(n)/math.log1p(max(1,max(counts))))

        left,right,cap=('#1c745f','#239a78','#65efb5' if n>3 else '#43c99a') if n else ('#192939','#253a50','#33495f')

        face(x,y,[(0,-h+8),(-16,-h+6),(-16,6),(0,8)],left)

        face(x,y,[(0,-h+8),(16,-h+2),(16,2),(0,8)],right)

        face(x,y,[(0,-h),(16,2-h),(0,8-h),(-16,6-h)],cap)

t(39,972,'Height scales with daily contributions',16,gray)

stamp=datetime.now(timezone.utc).strftime('%d %b %Y · %H:%M UTC')

t(717,972,'SYNC  '+stamp,16,mint,500,True)

add('</svg>')

svg='\n'.join(a)

ElementTree.fromstring(svg)

Path('dashboard.svg').write_text(svg,encoding='utf8')


# Share only the public chart series with the portfolio. No API access in the browser.
summary = {
    "updated": datetime.now(timezone.utc).isoformat(timespec="minutes"),
    "repositories": len(repos),
    "languages": [{"name": name, "color": colors.get(name, gray), "bytes": size}
                  for name, size in top],
    "commits": activity["totalCommitContributions"],
    "start": days[0]["date"],
    "counts": counts,
}
Path("activity.json").write_text(json.dumps(summary, separators=(",", ":")) + "\n", encoding="utf8")
