"""Junta a cena 3D e as musicas de videos/NN em video.mp4 e devolve a tracklist com horarios."""
import json, math, pathlib, subprocess
X = 6   # segundos de passagem entre as musicas
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
def hora(s): return f"{int(s)//3600}:{int(s)//60%60:02d}:{int(s)%60:02d}"
def som(n):
    p = pathlib.Path("videos")/n; v = json.loads((p/"video.json").read_text()); o = v["ordem"]; d = {i: dur(p/f"{i}.mp3") for i in set(o)}
    c = ["ffmpeg","-y","-loglevel","error"]; f = []; t = 0; faixas = []
    for k, i in enumerate(o):
        c += ["-i", str(p/f"{i}.mp3")]; f.append(f"[{k}:a]aresample=48000,volume={-18-v['volume'][i-1]:.2f}dB[a{k}]"); faixas.append(f"{hora(t)} {v['musicas'][i-1]}"); t += d[i]-X
    total = t+X; m = "a0"
    for k in range(1, len(o)): f.append(f"[{m}][a{k}]acrossfade=d={X}:c1=qsin:c2=qsin[x{k}]"); m = f"x{k}"
    # "camadas" no video.json (Station 03 em diante): musica 3 dB mais baixa, vento mais presente e radio distante. Sem isso, o som e o das Stations 01 e 02.
    novo = "radio" in v.get("camadas", []); fundo = ["-stream_loop","-1","-i","fundo.flac"] + (["-stream_loop","-1","-i","radio.ogg"] if novo else [])
    if novo: f.append(f"[{m}]volume=-3dB[mm];[{len(o)}:a]volume=-11.8dB[b];[{len(o)+1}:a]volume=-9dB[rd]"); mix = "[mm][b][rd]amix=inputs=3"
    else: f.append(f"[{len(o)}:a]volume={v.get('vento_db', -14.8)}dB[b]"); mix = f"[{m}][b]amix=inputs=2"
    f.append(f"{mix}:duration=first:normalize=0{',volume=2.7dB' if novo else ''},afade=t=in:d=4,afade=t=out:st={total-12:.2f}:d=12,alimiter=limit=0.89:level=0[o]")
    subprocess.run(c+fundo+["-filter_complex",";".join(f),"-map","[o]","-c:a","aac","-b:a","192k","som.m4a"], check=True)
    return p, v, faixas
def gerar(n):
    p, v, faixas = som(n)
    L = dur(p/"loop.mp4"); voltas = max(0, math.floor((dur("som.m4a")-dur(p/"intro.mp4")-dur(p/"outro.mp4"))/L+.02))
    pathlib.Path("lista.txt").write_text("\n".join([f"file {p}/intro.mp4"]+[f"file {p}/loop.mp4"]*voltas+[f"file {p}/outro.mp4"]))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","lista.txt","-i","som.m4a","-map","0:v","-map","1:a","-c","copy","-shortest","-movflags","+faststart","video.mp4"], check=True)
    v["descricao"] = v["historia"]+"\n\nTRACKLIST\n"+"\n".join(faixas)+"\n\nMusic and visuals made with AI tools.\n\n#DarkAmbient #SciFiAmbience #FocusMusic"
    print("Video pronto:", hora(dur("video.mp4"))); return v
if __name__ == "__main__":
    import sys; print(gerar(sys.argv[1])["descricao"])
