# Genera carruseles de Instagram 1080x1350 por categoria (Playwright + HTML).
# Uso: python3 generar-carruseles.py   (desde Disenos/Catalogo-Gym)
import os, base64, re
import subprocess, json, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(ROOT, "Proyectos", "video-draguz-f1", "assets")
names = {l.split("|")[0]: re.sub(r"\s*\(.*?\)","",l.split("|")[1]) for l in open(os.path.join(HERE, "lista.txt"), encoding="utf-8") if "|" in l}
SETS = [
 ("frases", "Frases de gym", "En español", ["GY-63","GY-62","GY-58","GY-67","GY-60","GY-65"]),
 ("chicas", "Para", "Ellas", ["GY-68","GY-11","GY-71","GY-70","GY-16","GY-69"]),
 ("animales", "Entrena como", "Animal", ["GY-34","GY-30","GY-31","GY-28","GY-33","GY-36"]),
 ("anime", "Anime", "Gym", ["GY-81","GY-82","GY-56","GY-90","GY-50","GY-87"]),
 ("divertidos", "Gym", "Divertido", ["GY-02","GY-24","GY-08","GY-29","GY-09","GY-23"]),
 ("motivacion", "Pura", "Motivación", ["GY-04","GY-22","GY-19","GY-47","GY-25","GY-17"]),
]
def uri(p):
    ext = p.rsplit(".",1)[1].replace("jpg","jpeg")
    return f"data:image/{ext};base64," + base64.b64encode(open(p,"rb").read()).decode()
F = lambda w: uri(os.path.join(A,"fonts",f"montserrat-latin-{w}-normal.woff2")).replace("image/woff2","font/woff2")
BG = uri(os.path.join(A,"img","bg-clouds-m.webp")); LOGO = uri(os.path.join(A,"img","logo-sin-fondo.png"))
MONO = uri(os.path.join(A,"fonts","jetbrains-mono-latin-700-normal.woff2")).replace("image/woff2","font/woff2")
CSS = f"""@font-face{{font-family:M;font-weight:900;src:url({F(900)})}}@font-face{{font-family:M;font-weight:700;src:url({F(700)})}}
@font-face{{font-family:J;src:url({MONO})}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;font-family:M;color:#fff;
background:#09090c url({BG}) center/cover;position:relative}}
.v{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(42,27,61,.15),rgba(9,9,12,.85))}}
.t{{position:absolute;left:0;right:0;text-align:center;text-transform:uppercase;font-weight:900;letter-spacing:-.03em;line-height:.95}}
.r{{color:#e3000f;text-shadow:0 0 40px rgba(227,0,15,.55)}}
.logo{{position:absolute;right:40px;bottom:34px;width:190px}}
.code{{position:absolute;left:44px;bottom:50px;font-family:J;font-size:28px;letter-spacing:.12em;color:#bbb}}
.card{{position:absolute;border-radius:28px;overflow:hidden;box-shadow:0 0 60px rgba(227,0,15,.35),0 20px 60px #000;border:3px solid rgba(255,255,255,.12)}}
.card img{{width:100%;display:block}}
.chip{{position:absolute;left:50%;transform:translateX(-50%) rotate(-3deg);background:#e3000f;padding:18px 44px;border-radius:18px;
font-weight:900;font-size:46px;text-transform:uppercase;white-space:nowrap;border:4px dashed rgba(255,255,255,.85);box-shadow:0 0 40px rgba(227,0,15,.6)}}
.n{{position:absolute;top:40px;right:44px;font-family:J;font-size:30px;color:#ddd}}"""
def page(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=v></div>{body}</body></html>"
def cover(a,b,codes):
    pos=[(60,430,-6),(560,420,5),(60,850,4),(560,840,-5)]
    cards="".join(f'<div class=card style="left:{x}px;top:{y}px;width:460px;transform:rotate({r}deg)"><img src="{uri(os.path.join(HERE,"mockups",c+".jpg"))}"></div>' for c,(x,y,r) in zip(codes[:4],pos))
    return page(f'<div class=t style="top:90px;font-size:84px">{a}</div><div class="t r" style="top:180px;font-size:{150 if len(b)<10 else 96}px">{b}</div>{cards}<div class=chip style="top:1150px">Desliza 👉</div>'.replace(" 👉"," →"))
def slide(c,i,n):
    return page(f'<div class=n>{i}/{n}</div><div class=card style="left:115px;top:150px;width:850px"><img src="{uri(os.path.join(HERE,"mockups",c+".jpg"))}"></div>'
                f'<div class=t style="top:1035px;font-size:{68 if len(names[c])<20 else 50}px">{names[c]}</div><div class="t r" style="top:1120px;font-size:40px;font-family:J;letter-spacing:.08em">Regular u oversize · DTF</div><div class=code>{c}</div><img class=logo src="{LOGO}">')
def close():
    rows=[("100% algodón","Playera regular u oversize"),("Estampado DTF","Colores vivos y duraderos"),("2 a 3 días","Con 50% de anticipo"),("Mayoreo","Desde 8 piezas")]
    r="".join(f'<div style="position:absolute;left:110px;right:110px;top:{430+i*150}px;height:126px;border-radius:24px;background:{"#e3000f" if i%2 else "rgba(255,255,255,.95)"};color:{"#fff" if i%2 else "#09090c"};display:flex;flex-direction:column;justify-content:center;padding-left:44px"><b style="font-size:48px;text-transform:uppercase">{a}</b><span style="font-size:30px;font-weight:700">{b}</span></div>' for i,(a,b) in enumerate(rows))
    return page(f'<div class=t style="top:120px;font-size:80px">¿Cuál te</div><div class="t r" style="top:210px;font-size:130px">llevas?</div>{r}'
                f'<div class=t style="top:1060px;font-size:44px">WhatsApp 81 2341 2206</div><div class=t style="top:1120px;font-size:40px;color:#ccc;font-family:J">draguzshop.com</div><img class=logo src="{LOGO}" style="right:50%;transform:translateX(50%);bottom:30px;width:200px">')
out=os.path.join(HERE,"carruseles")
jobs=[]; tmp=tempfile.mkdtemp()
for key,a,t,codes in SETS:
    d=os.path.join(out,key); os.makedirs(d,exist_ok=True)
    slides=[cover(a,t,codes)]+[slide(c,i+1,len(codes)) for i,c in enumerate(codes)]+[close()]
    for k,h in enumerate(slides):
        hp=os.path.join(tmp,f"{key}-{k}.html"); open(hp,"w",encoding="utf-8").write(h)
        jobs.append([hp,os.path.join(d,f"{k+1:02d}.jpg")])
jp=os.path.join(tmp,"jobs.json"); json.dump(jobs,open(jp,"w"))
JS = """const {chromium}=require('playwright');const jobs=require(process.argv[1]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [h,o] of jobs){await p.goto('file://'+h);await p.waitForTimeout(150);await p.screenshot({path:o,type:'jpeg',quality:90});}
await b.close();console.log(jobs.length+' slides');})();"""
# Requiere Node con playwright disponible globalmente
subprocess.run(["node","-e",JS,jp],check=True)
