"""Shorts do Ambient Alone no YouTube: terca, quinta e sabado as 20:00 (Brasilia). shorts.txt: desligado, teste (so monta) ou ligado.
Escolhe sozinho: o primeiro short ainda nao publicado da Station mais nova que ja estreou; depois, o das anteriores. Sem short inedito, nao publica nada."""
import datetime as dt, glob, json, os
import short
CANAL, HORA = "ambientalone", 20   # CANAL e a trava: nunca publica em outro canal
BRT = dt.timezone(dt.timedelta(hours=-3))
def conectar():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    e = {k: os.environ[k].strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=e["YT_REFRESH_TOKEN"], client_id=e["YT_CLIENT_ID"], client_secret=e["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token"))
    c = yt.channels().list(part="snippet,contentDetails", mine=True).execute().get("items", []); nome = c[0]["snippet"]["title"] if c else "nenhum"
    if CANAL not in nome.lower().replace(" ", ""): raise SystemExit(f"A chave abre '{nome}', nao o canal certo. Nada foi publicado.")
    return yt, c[0]["contentDetails"]["relatedPlaylists"]["uploads"]
def escolher(yt, envios):
    ja, pag = set(), None
    while True:
        r = yt.playlistItems().list(part="snippet", playlistId=envios, maxResults=50, pageToken=pag).execute(); ja |= {i["snippet"]["title"] for i in r["items"]}; pag = r.get("nextPageToken")
        if not pag: break
    for p in sorted(glob.glob("videos/*/shorts.json"), reverse=True):
        n = p.split("/")[1]; vid = json.load(open(f"videos/{n}/video.json")).get("id")
        i = yt.videos().list(part="status", id=vid).execute().get("items", []) if vid else []
        if not i or i[0]["status"]["privacyStatus"] != "public": print("Station ainda nao estreou:", n); continue
        for k, c in enumerate(json.load(open(p))):
            if c["titulo"] not in ja: return n, k
    return None
def main():
    modo = open("shorts.txt").read().strip()
    if modo == "desligado": print("Shorts desligados."); return
    if modo not in ("ligado", "teste"): raise SystemExit("Modo desconhecido: "+modo)
    yt, envios = conectar(); e = escolher(yt, envios)
    if not e: print("Sem short inedito: escrever novos em videos/NN/shorts.json."); return
    if modo == "ligado" and os.environ.get("EVENTO") == "push": print("Shorts ligados. Proximo da fila: Station", e[0], "numero", e[1]+1); return
    c, v = short.gerar(e[0], e[1], "short.mp4"); nome = v["titulo"].split(" — ")[0]
    if modo == "teste": print("Teste pronto, nada publicado:", c["titulo"]); return
    from googleapiclient.http import MediaFileUpload
    agora = dt.datetime.now(BRT); quando = agora.replace(hour=HORA, minute=0, second=0, microsecond=0); st = {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if quando > agora+dt.timedelta(minutes=15): st.update(privacyStatus="private", publishAt=quando.isoformat())
    texto = " ".join(c["frases"])+f"\n\nStation {e[0]}: {nome}. The full 2 hours are on this channel.\nhttps://youtu.be/{v['id']}\n\nMusic and visuals made with AI tools.\n\n#darkambient #scifi #shorts"
    r = yt.videos().insert(part="snippet,status", body={"snippet": {"title": c["titulo"][:100], "description": texto, "tags": v["tags"], "categoryId": "10", "defaultLanguage": "en"}, "status": st},
        media_body=MediaFileUpload("short.mp4", mimetype="video/mp4", resumable=True)).execute(num_retries=5)
    print("Short:", c["titulo"], "|", f"{quando:%d/%m %H:%M}" if "publishAt" in st else "no ar", "https://youtu.be/"+r["id"])
if __name__ == "__main__": main()
