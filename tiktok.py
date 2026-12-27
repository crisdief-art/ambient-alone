"""Monta a versao em pe de 59 min (tiktok-NN.mp4): 1 min com legendas + voltas do laco ate completar, com o som do video longo."""
import math, pathlib, subprocess, sys
from gerar import som, dur
n = sys.argv[1]; p, v, _ = som(n); MIN = 59; T = MIN*60; saida = f"tiktok-{n}.mp4"
pathlib.Path("lista.txt").write_text("\n".join([f"file {p}/tiktok-intro.mp4"]+[f"file {p}/tiktok-loop.mp4"]*math.ceil((T-dur(p/"tiktok-intro.mp4"))/dur(p/"tiktok-loop.mp4"))))
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","som.m4a","-t",str(T),"-af",f"afade=t=out:st={T-15}:d=15","-c:a","aac","-b:a","192k","corte.m4a"], check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","lista.txt","-i","corte.m4a","-map","0:v","-map","1:a","-c","copy","-t",str(T),"-movflags","+faststart",saida], check=True)
d = dur(saida); assert abs(d-T) < 1, d
assert pathlib.Path(saida).stat().st_size < 2_000_000_000
print("Pronto:", saida, d)
