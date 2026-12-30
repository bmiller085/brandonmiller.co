"""Assemble the design preview from the live pages: same HTML, switchable stylesheets."""
import re, shutil
from pathlib import Path
SITE=Path("/home/user/brandonmiller.co"); OUT=Path("/tmp/claude-0/s/395872865458/scratchpad/redesign")
VIEWS=[("home","index"),("book","book"),("about","about"),("contact","contact"),("checklist-thanks","checklist-thanks"),("privacy-policy","privacy-policy"),("terms","terms"),("not-found","404")]
ROUTE={"/":"home",**{f"/{v}":v for v,_ in VIEWS if v not in("home","not-found")}}
def links(h):
    def r(m):
        u=m.group(1); path,_,frag=u.partition("#"); path,_,q=path.partition("?")
        if u.startswith("/s/"): return 'href="#checklist-thanks"'
        if path in ROUTE: return f'href="#{frag or ROUTE[path]}"'+(f' data-topic="{q.split("=")[1]}"' if q else "")
        return m.group(0)
    h=re.sub(r'href="(/[^"]*)"',r,h).replace(" download>",">")
    return h.replace('src="/assets/img/','src="img/')
idx=(SITE/"index.html").read_text()
grab=lambda s,p: links(re.search(p,s,re.S).group(0))
header=grab(idx,r'<header class="site-header">.*?</header>').replace(' aria-current="page"',""); footer=grab(idx,r'<footer class="site-footer">.*?</footer>')
views="".join(f'<div data-view="{v}"{"" if v=="home" else " hidden"}>'+links(re.search(r'<main id="main">(.*?)</main>',(SITE/f"{f}.html").read_text(),re.S).group(1))+"</div>" for v,f in VIEWS)
(OUT/"img").mkdir(exist_ok=True)
for n in("cover.webp","cover-3d.webp","headshot.webp"): shutil.copy(SITE/"assets/img"/n,OUT/"img"/n)
for n in("montserrat","newsreader","outfit"): shutil.copy(SITE/f"assets/fonts/{n}.woff2",OUT/f"fonts/{n}.woff2")
shutil.copy(SITE/"assets/css/site.css",OUT/"css/current.css"); shutil.copy(SITE/"assets/js/site.js",OUT/"site.js")
css=lambda n:(OUT/f'css/{n}.css').read_text().replace('../fonts/','fonts/')
styles='\n'.join(f'<style data-d="{d}">\n{css(n)}</style>' for n,d in [('base','shapes ledger billboard'),('shapes','shapes'),('ledger','ledger'),('billboard','billboard'),('current','current')])
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bold redesign options</title>
<meta name="claude:search" content="An interactive website preview for a business book author. Every page of the site can be browsed in three new bold visual designs plus the current one, using a switcher at the bottom. Also: website redesign comparison, design options, mockup.">
{styles}
<style>
:root{{color-scheme:light}}
#sw{{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:90;display:flex;gap:4px;padding:5px;background:#0b0b0d;border:2px solid #fff;box-shadow:0 8px 30px rgba(0,0,0,.35);max-width:calc(100% - 16px)}}
#sw button{{font:600 15px/1 system-ui,sans-serif;letter-spacing:0;text-transform:none;color:#fff;background:none;border:0;min-height:44px;padding:0 16px;cursor:pointer}}
#sw button[aria-pressed=true]{{background:#fff;color:#0b0b0d}}
#sw button:focus-visible{{outline:3px solid #c8a86c;outline-offset:-3px}}
.site-footer{{padding-bottom:110px!important}}
body:has(.buy-bar.show) #sw{{bottom:92px}}
@media(max-width:480px){{#sw button{{padding:0 11px;font-size:14px}}}}
</style>
<script>
var D=["shapes","ledger","billboard","current"];
function setDesign(d){{document.querySelectorAll("style[data-d]").forEach(function(l){{l.media=l.dataset.d.split(" ").indexOf(d)<0?"not all":"all"}});document.documentElement.dataset.design=d;try{{localStorage.setItem("bm-design",d)}}catch(e){{}}document.querySelectorAll("#sw button").forEach(function(b){{b.setAttribute("aria-pressed",b.dataset.set===d)}})}}
var first="shapes";try{{var s=localStorage.getItem("bm-design");if(D.indexOf(s)>=0)first=s}}catch(e){{}}
setDesign(first);
</script></head><body>
<a class="skip-link" href="#main">Skip to content</a>
{header}
<main id="main">{views}</main>
{footer}
<div id="sw" role="group" aria-label="Design"><button data-set="shapes">Shapes</button><button data-set="ledger">Ledger</button><button data-set="billboard">Billboard</button><button data-set="current">Current</button></div>
<script>
document.addEventListener("submit",function(e){{e.preventDefault();e.stopImmediatePropagation();var f=e.target,s=f.querySelector(".form-status")||f.parentElement.querySelector(".form-status");if(s){{s.hidden=false;s.textContent="Preview only: nothing was sent."}}}},true);
</script>
<script src="site.js"></script>
<script>
{{
const views=[...document.querySelectorAll("[data-view]")];
const show=()=>{{const id=location.hash.slice(1)||"home";let v=document.querySelector(`[data-view="${{id}}"]`),t=null;
 if(!v){{t=document.getElementById(id);v=t&&t.closest("[data-view]")||(id==="main"?views.find(x=>!x.hidden):document.querySelector('[data-view="not-found"]'))}}
 views.forEach(x=>x.hidden=x!==v);
 document.querySelectorAll(".site-nav a").forEach(a=>a.getAttribute("href")==="#"+v.dataset.view?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current"));
 document.getElementById("site-nav").classList.remove("open");document.querySelector(".nav-toggle").setAttribute("aria-expanded","false");
 t?t.scrollIntoView({{behavior:"instant"}}):scrollTo({{top:0,behavior:"instant"}})}};
addEventListener("hashchange",show);show();
document.addEventListener("click",e=>{{const a=e.target.closest("a[data-topic]");if(a)document.getElementById("c-topic").value=a.dataset.topic}});
document.querySelectorAll("#sw button").forEach(b=>b.onclick=()=>setDesign(b.dataset.set));setDesign(document.documentElement.dataset.design);
}}
</script></body></html>'''
(OUT/"index.html").write_text(html); print("ok",re.findall(r'(?:href|src)="/[^"]*"',html))
