"""Short do Ambient Alone (28 s, em pe), no nivel das chamadas do King Bale: a cena realista da Station revelando o gigante, camera que avanca, luz que respira com a musica e a historia palavra por palavra.
Uso: python short.py NN K saida.mp4   (K = numero do short em videos/NN/shorts.json, comecando em 0)"""
import json, pathlib, subprocess, sys, tempfile
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, F, T, SR = 1080, 1920, 30, 28, 48000
FIM = 21.0   # quando a historia acaba e entra o convite
def fonte(t, w): f = ImageFont.truetype("fonte/Montserrat.ttf", t); f.set_variation_by_axes([w]); return f
def ler(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-f","f32le","-ac","2","-ar",str(SR),"-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def suave(v, a, b): v = np.clip((v-a)/(b-a), 0, 1); return v*v*(3-2*v)
def musica(p, i, saida):
    """Escolhe o trecho que cresce ate o convite (21 s) e junta o vento do canal. Devolve o volume por quadro."""
    x = ler(p/f"{i}.mp3"); n = SR//2; e = np.sqrt((x[:len(x)//n*n].mean(1).reshape(-1, n)**2).mean(1)+1e-9); d = 20*np.log10(e)
    m = lambda k, a, b: d[k+2*a:k+2*b].mean(); k = max(range(10, len(d)-2*T-8), key=lambda k: m(k, 18, 26)+.7*(m(k, 18, 26)-m(k, 3, 12))-3*max(0, -30-m(k, 0, 4)))
    s = x[k*n:k*n+T*SR].copy(); v = ler("fundo.flac")[SR*5:SR*(5+T)]; s = s/np.sqrt((s**2).mean())*.12+v/np.sqrt((v**2).mean())*.022
    pathlib.Path(saida+".raw").write_bytes(s.astype(np.float32).tobytes())
    subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ac","2","-ar",str(SR),"-i",saida+".raw","-af",f"afade=t=in:d=0.6,loudnorm=I=-15:TP=-1.2:LRA=9,aresample={SR},afade=t=out:st={T-1.6}:d=1.6",saida], check=True)
    y = np.abs(ler(saida)[:T*SR].mean(1)); y = np.sqrt((y[:T*SR].reshape(T*F, -1)**2).mean(1)); y = np.convolve(np.pad(y, 8, "edge"), np.hanning(17)/np.hanning(17).sum(), "valid"); lo, hi = np.percentile(y, [10, 97]); return np.clip((y-lo)/(hi-lo+1e-9), 0, 1)
def letra(s, tam, peso, cor):
    f = fonte(tam, peso)
    while f.getlength(s) > 930: tam -= 2; f = fonte(tam, peso)
    m = 60; im = Image.new("RGBA", (int(f.getlength(s))+2*m, int(tam*1.3)+2*m)); b = im.copy(); ImageDraw.Draw(b).text((m, m), s, font=f, fill=(2, 6, 12, 255), stroke_width=3, stroke_fill=(2, 6, 12, 255)); b = b.filter(ImageFilter.GaussianBlur(16))
    b = Image.alpha_composite(b, b); im = Image.alpha_composite(b, im); ImageDraw.Draw(im).text((m, m), s, font=f, fill=cor); return np.asarray(im).astype(np.float32)/255, m, f.getlength(s)
def linhas(s, tam):
    """Quebra em 1 a 3 linhas equilibradas, sem palavra sozinha no fim."""
    from itertools import combinations
    f = fonte(tam, 800); ps = s.split()
    for n in range(1, 5):
        op = [[" ".join(ps[a:b]) for a, b in zip((0, *c), (*c, len(ps)))] for c in combinations(range(1, len(ps)), n-1)]
        m = min(op, key=lambda q: max(map(f.getlength, q)), default=None)
        if m and max(map(f.getlength, m)) <= 900: return m
    return [s]
def por(q, l, x, y, a):
    h, w = l.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x+w), min(H, y+h)
    if a <= .004 or x1 <= x0 or y1 <= y0: return
    c = l[y0-y:y1-y, x0-x:x1-x]; k = c[..., 3:]*a; z = q[y0:y1, x0:x1]; z[:] = np.clip(z*(1-k)+c[..., 2::-1]*255*k, 0, 255).astype(np.uint8)
def gerar(n, k, saida):
    p = pathlib.Path("videos")/n; c = json.loads((p/"shorts.json").read_text())[k]; v = json.loads((p/"video.json").read_text()); tmp = tempfile.mkdtemp(); luz = musica(p, c["musica"], tmp+"/a.wav")
    TAM, Y = 90, 290; palavras = []; passo = (FIM-.4)/len(c["frases"])
    for j, fr in enumerate(c["frases"]):
        ini = .15 if j == 0 else .4+j*passo; fim = .4+(j+1)*passo-.35; i = 0
        for r, l in enumerate(linhas(fr, TAM)):
            esp = fonte(TAM, 800).getlength(" "); ls = [letra(w, TAM, 800, (244, 247, 250, 255)) for w in l.split()]; x = (W-sum(a[2] for a in ls)-esp*(len(ls)-1))/2
            for im, m, larg in ls: palavras.append((im, x-m, Y+r*TAM*1.22-m, ini+i*.24, fim)); x += larg+esp; i += 1
    nome = v["titulo"].split(" — ")[0]; fecho = [(letra(f"STATION {n}", 60, 600, (255, 196, 120, 255)), 300, 0), (letra(nome, 108, 900, (255, 255, 255, 255)), 385, .25), (letra("Full 2 hours on this channel", 54, 700, (244, 247, 250, 255)), 540, .8), (letra("AMBIENT ALONE", 40, 500, (200, 212, 224, 255)), 625, 1.1)]
    ent = subprocess.Popen(["ffmpeg","-v","error","-stream_loop","-1","-i",str(p/"tiktok-loop.mp4"),"-ss",str(c["inicio"]),"-t",str(T+1),"-vf",f"fps={F},scale=in_color_matrix=bt709:in_range=tv","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
    sai = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(F),"-i","-","-i",tmp+"/a.wav","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709",
        "-c:v","libx264","-preset","medium","-crf","17","-maxrate","12M","-bufsize","24M","-c:a","aac","-b:a","256k","-t",str(T),"-movflags","+faststart",saida], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vin = 1-.42*np.clip(np.hypot((xx-W/2)/(W*.78), (yy-H*.52)/(H*.62))-.45, 0, 1); vin = np.dstack([(vin*255).astype(np.uint8)]*3)
    rng = np.random.default_rng(3); grao = [cv2.merge([g]*3) for g in (rng.normal(128, 4.2, (H, W)).clip(0, 255).astype(np.uint8) for _ in range(6))]
    for q in range(T*F):
        t = q/F; b = ent.stdout.read(W*H*3)
        if len(b) < W*H*3: raise SystemExit("A cena acabou antes da hora.")
        im = np.frombuffer(b, np.uint8).reshape(H, W, 3); z = 1.02+.085*suave(t, 0, FIM)+.05*suave(t, FIM-.2, T); L = luz[q]   # avanco lento da camera e novo impulso no convite
        im = cv2.warpAffine(im, np.float32([[z, 0, W/2*(1-z)+5*np.sin(t*.5)], [0, z, H*.56*(1-z)+4*np.sin(t*.37)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        ex = (.92+.16*L)*(1+.35*np.exp(-max(0, t-FIM)*2.2)*(t >= FIM))*(suave(t, -.3, .35)); im = cv2.convertScaleAbs(im, alpha=1.07*ex, beta=-5)
        claro = cv2.resize(im, (W//4, H//4), interpolation=cv2.INTER_AREA); g = cv2.subtract(cv2.cvtColor(claro, cv2.COLOR_BGR2GRAY), 112); claro = cv2.GaussianBlur(cv2.multiply(claro, cv2.merge([g]*3), scale=1/70), (0, 0), 9); im = cv2.addWeighted(im, 1, cv2.resize(claro, (W, H)), .45+.75*L, 0)   # brilho nas luzes, com a musica
        im = cv2.multiply(im, vin, scale=1/255); im = cv2.addWeighted(im, 1, grao[q % 6], 1, -128)
        for l, x, y, a, f in palavras:
            if a <= t < f+.4: por(im, l, x, y+14*(1-suave(t, a, a+.45)), suave(t, a, a+.45)*(1-suave(t, f, f+.4)))
        for (l, m, larg), y, at in fecho:
            if t > FIM+at: por(im, l, (W-larg)/2-m, y-m, suave(t, FIM+at, FIM+at+.6)*(1-suave(t, T-.5, T)*.0))
        sai.stdin.write(im.tobytes())
    ent.kill(); sai.stdin.close()
    if sai.wait(): raise SystemExit("Erro no ffmpeg")
    print("Pronto:", saida); return c, v
if __name__ == "__main__": gerar(sys.argv[1], int(sys.argv[2]), sys.argv[3])
