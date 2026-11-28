"""Plot measured relative separation and projected winding with the verified turns."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def transverse(q, axis):
    axis = axis / np.linalg.norm(axis)
    v = np.eye(3)[np.argmin(abs(axis))]
    e = v - axis.dot(v) * axis
    e /= np.linalg.norm(e)
    w = np.cross(axis, e)
    xy = np.column_stack((np.sum(q * e, axis=1), np.sum(q * w, axis=1)))
    angle = np.unwrap(np.arctan2(xy[:, 1], xy[:, 0]))
    return xy, (angle - angle[0]) / (2 * np.pi)


def controls():
    T = np.linspace(0, 1, 257)
    q = np.column_stack((np.zeros_like(T), np.cos(4*np.pi*T), -np.sin(4*np.pi*T)))
    xy, cycles = transverse(q, np.array([1., 0., 0.]))
    assert np.allclose(np.linalg.norm(xy, axis=1), 1)
    assert np.max(abs(cycles + 2*T)) < 1e-12
    print("A manufactured clockwise double revolution recovered its unit radius and signed angle.")


def plot(root):
    raw = root / ".local-data/smooth-reception-flight-2026-11-23"
    base = raw / "history"
    get = lambda f: json.loads((base / f).read_text())
    events = [get("skew-incoming-radial.json")["radial_minimum"],
              get("skew-cycle-maximum.json")["radial_maximum"],
              next(x["convex_radial_event"] for x in get("skew-cycle-coast4096.json")["targets"] if "convex_radial_event" in x)]
    trace = np.genfromtxt(raw / "spatial/dyadic-h8192-t320.csv", names=True, delimiter=",")
    if trace["t"][-1] < 319 or len(events) != 3:
        raise ValueError("Incomplete spatial history")
    state = lambda label: np.column_stack([trace[f"{c}{label}"] for c in "xyz"])
    q = state(1) - state(0)
    axis = np.array([trace[f"v{c}0"][-1] for c in "xyz"])
    select = (trace["t"] >= 23) & (trace["t"] <= 320)
    xy, turns = transverse(q[select], axis)
    if not np.max(np.diff(turns)) < 0:
        raise ValueError("Measured display does not resolve monotone winding")
    print("turns", turns[-1], "projection range", xy.min(0), xy.max(0))
    scale = 2
    im = Image.new("RGB", (1280*scale, 672*scale), "white")
    draw = ImageDraw.Draw(im)
    ink, soft, grid = "#173542", "#4e6570", "#d5e0e2"
    teal, orange, gray = "#006e70", "#b34f20", "#a8bbc0"
    fonts = Path("/System/Library/Fonts/Supplemental")
    def text(x, y, msg, size=15, color=ink, bold=False, anchor="la"):
        face = ImageFont.truetype(str(fonts/("Arial Bold.ttf" if bold else "Arial.ttf")), size*scale)
        draw.text((x*scale, y*scale), msg, fill=color, font=face, anchor=anchor)
    def line(pts, color=ink, width=1):
        draw.line([(round(x*scale), round(y*scale)) for x, y in pts], fill=color, width=round(width*scale), joint="curve")
    def point(x, y, r, color):
        draw.ellipse([(x-r)*scale, (y-r)*scale, (x+r)*scale, (y+r)*scale], fill=color, outline="white", width=scale)
    def axes(rect, domain, xs, ys, grid_x=False):
        x0, y0, x1, y1 = rect
        low, high, bottom, top = domain
        def mapping(x,y):
            return x0+(x-low)*(x1-x0)/(high-low), y1-(y-bottom)*(y1-y0)/(top-bottom)
        for y in ys:
            _, k = mapping(low,y)
            line([(x0,k),(x1,k)],grid);text(x0-9,k,str(y),12,soft,anchor="rm")
        for x in xs:
            k,_ = mapping(x,bottom)
            if grid_x:line([(k,y0),(k,y1)],grid)
            line([(k,y1),(k,y1+4)],soft);text(k,y1+7,str(x),12,soft,anchor="ma")
        line([(x0,y0),(x0,y1),(x1,y1)],soft)
        return mapping
    text(52,27,"Free capture of a skew pair",34,bold=True)
    text(53,77,"Two opposite polarities begin on straight, subwake histories and then follow the same sharp-reception acceleration law.",17,soft)
    line([(53,112),(1227,112)],grid)
    text(53,137,"Separation during formation",22,bold=True)
    text(53,169,"Points mark three independently enclosed turning events.",15,soft)
    text(53,206,"Euclidean gap",14,soft)
    mp=axes((88,238,794,499),(0,90,0,10),[0,10,20,30,40,50,60,70,80,90],[0,2,4,6,8,10])
    early=(trace["t"]<=90)
    line([mp(t,r) for t,r in zip(trace["t"][early],trace["d"][early])],teal,2.4)
    positions=[(23,-15),(40,-18),(50,18)]
    for ev,(dx,dy) in zip(events,positions):
        t=np.mean(ev["time"]);r=np.mean(ev["gap"]);x,y=mp(t,r)
        point(x,y,5,orange)
        pos=(x+dx,y+dy)
        line([(x+2,y+(4 if dy>0 else -4)),(pos[0]-2,pos[1]-(8 if dy>0 else -8))],orange)
        text(*pos,f"{r:.3f}",14,orange,True,"lm")
    text(794,535,"Absolute time",14,soft,anchor="ra")
    text(846,137,"Winding around the flight axis",22,bold=True)
    text(846,169,"Trailer position in transverse projection",15,soft)
    span=max(np.abs(xy).max()*1.08,1)
    span=np.ceil(span*2)/2
    ticks=np.array([-span,0,span]);ticks=[int(a) if a==int(a) else a for a in ticks]
    proj=axes((904,225,1174,495),(-span,span,-span,span),ticks,ticks,True)
    t=trace["t"][select]
    # A fading line encodes elapsed time within the measured interval.
    groups=np.linspace(0,len(t)-1,65).astype(int)
    for i,(a,b) in enumerate(zip(groups,groups[1:])):
        col=tuple(np.rint((1-i/63)*np.array([172,199,202])+(i/63)*np.array([0,93,98])).astype(int))
        line([proj(x,y) for x,y in xy[a:b+1]],col,1.65)
    x,y=proj(0,0);point(x,y,3,orange)
    text(1039,535,f"{abs(turns[-1]):.2f} measured turns from time 23 to 320",14,soft,anchor="ma")
    line([(53,568),(1227,568)],grid)
    text(53,592,"The all-time bound",17,bold=True)
    text(235,592,"Every launch in the verified neighborhood keeps a varying gap and winds in one direction after time 23.",16,ink)
    text(53,630,"Curves show the free Cartesian trajectory at step 1/8192. The projected axis uses the leader velocity at time 320.",14,soft)
    dest=root/"content/assets/images/codex-generated/smooth-reception-skew-capture.png"
    im.save(dest,optimize=True)
    print(dest)


if __name__ == "__main__":
    args=argparse.ArgumentParser();args.add_argument("--controls",action="store_true")
    if args.parse_args().controls:controls()
    else:plot(Path(__file__).resolve().parents[5])
