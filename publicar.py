"""Robo do Ambient Alone. publicar.txt diz o que fazer: 'conferir' | 'playlists' (uma por Station) | 'bio' (troca a bio pela de bio-youtube.txt) | 'limpar' (tira a frase FRASE das descricoes dos videos e playlists e troca a bio; nao mexe no selo de conteudo sintetico) | 'NN texto ID' (corrige a historia) | 'NN cancelar ID' (tira do agendamento um video antigo que ainda nao estreou; fica privado) | 'NN teste' (privado) | 'NN publico' | 'NN 2027-01-04T12:00' (agendado, Brasilia)."""
import os, time
CANAL = "ambientalone"   # trava: nunca publica em outro canal
BIO = open("bio-youtube.txt", encoding="utf-8").read().strip()
CHAVES = '"dark ambient" "ambient guitar" "sci-fi ambience" "winter ambience" "focus music" "study music" "sleep music" "isolated outpost"'
def comentar(yt, canal):
    """Um comentario do canal em cada video ja publico. Nunca repete e nunca comenta em video de outro canal."""
    import glob, json
    for p in sorted(glob.glob("videos/*/video.json")):
        v = json.load(open(p))
        if not (v.get("id") and v.get("comentario")): continue
        i = yt.videos().list(part="snippet,status", id=v["id"]).execute().get("items", [])
        if not i or i[0]["snippet"]["channelId"] != canal or i[0]["status"]["privacyStatus"] != "public": print("Ainda nao publico:", v["id"]); continue
        ja = yt.commentThreads().list(part="snippet", videoId=v["id"], maxResults=100, order="time").execute().get("items", [])
        if any(t["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == canal for t in ja): print("Ja comentado:", v["id"]); continue
        yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": v["id"], "topLevelComment": {"snippet": {"textOriginal": v["comentario"]}}}}).execute(); print("Comentado:", v["id"])
FRASE = "Music and visuals made with AI tools."
def limpar(yt, canal):
    """Tira FRASE das descricoes ja publicadas ou agendadas. So troca o texto: status, estreia e selo de conteudo sintetico ficam como estao."""
    tira = lambda d: d.replace("\n\n"+FRASE, "").replace(FRASE, "").strip()
    envios = yt.channels().list(part="contentDetails", id=canal).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]; ids, pag = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=envios, maxResults=50, pageToken=pag).execute(); ids += [i["contentDetails"]["videoId"] for i in r["items"]]; pag = r.get("nextPageToken")
        if not pag: break
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,status", id=",".join(ids[k:k+50])).execute()["items"]:
            i = v["snippet"]
            if i["channelId"] != canal or FRASE not in i["description"]: print("Sem a frase:", v["id"], "| IA no texto:", "AI" in i["description"], "|", v["status"]); continue
            n = {c: i[c] for c in ("title", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if c in i}; n["description"] = tira(i["description"])
            yt.videos().update(part="snippet", body={"id": v["id"], "snippet": n}).execute()
            d = yt.videos().list(part="snippet,status", id=v["id"]).execute()["items"][0]; s = d["status"]
            print("Video limpo:", v["id"], FRASE not in d["snippet"]["description"], "|", s["privacyStatus"], s.get("publishAt", ""), "| selo:", s.get("containsSyntheticMedia"))
    pag = None
    while True:
        l = yt.playlists().list(part="snippet,status", mine=True, maxResults=50, pageToken=pag).execute()
        for x in l.get("items", []):
            if FRASE not in x["snippet"].get("description", ""): continue
            n = {c: x["snippet"][c] for c in ("title", "defaultLanguage") if c in x["snippet"]}; n["description"] = tira(x["snippet"]["description"])
            yt.playlists().update(part="snippet,status", body={"id": x["id"], "snippet": n, "status": {"privacyStatus": x["status"]["privacyStatus"]}}).execute(); print("Playlist limpa:", x["snippet"]["title"])
        pag = l.get("nextPageToken")
        if not pag: break
def playlists(yt, canal, novo=None):
    """Uma playlist por Station. Fica privada ate o video estrear e so entao vira publica. Pode rodar quantas vezes quiser: nao repete nada."""
    import glob, json, string
    tem, pag = {}, None
    while True:
        l = yt.playlists().list(part="snippet,status", mine=True, maxResults=50, pageToken=pag).execute()
        for x in l.get("items", []): tem.setdefault(x["snippet"]["title"].split(":")[0], x)
        pag = l.get("nextPageToken")
        if not pag: break
    for p in sorted(glob.glob("videos/*/video.json")):
        v = json.load(open(p)); n = p.split("/")[1]; vid = novo[1] if novo and novo[0] == n else v.get("id")
        if not vid: continue
        i = yt.videos().list(part="snippet,status", id=vid).execute().get("items", [])
        if not i or i[0]["snippet"]["channelId"] != canal: print("Playlist: video nao encontrado no canal:", vid); continue
        quer = "public" if i[0]["status"]["privacyStatus"] == "public" else "private"
        nome = string.capwords(v["titulo"].split(" \u2014 ")[0]); x = tem.get(f"Station {n}")
        if not x:
            texto = v["historia"].split("\n\n")[0]+f"\n\nEverything from Station {n} of Ambient Alone: dark ambient music for focus, reading, relaxation and sleep."
            x = yt.playlists().insert(part="snippet,status", body={"snippet": {"title": f"Station {n}: {nome} | Dark Ambient Music", "description": texto, "defaultLanguage": "en"}, "status": {"privacyStatus": quer}}).execute(num_retries=3); time.sleep(5)
        elif quer == "public" and x["status"]["privacyStatus"] != "public":
            k = {c: x["snippet"][c] for c in ("title", "description", "defaultLanguage") if c in x["snippet"]}
            x = yt.playlists().update(part="snippet,status", body={"id": x["id"], "snippet": k, "status": {"privacyStatus": "public"}}).execute()
        if not yt.playlistItems().list(part="id", playlistId=x["id"], videoId=vid).execute().get("items"):
            yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": x["id"], "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute(num_retries=3)
        q = len(yt.playlistItems().list(part="id", playlistId=x["id"], maxResults=50).execute().get("items", []))
        print("Playlist:", x["snippet"]["title"], "|", x["status"]["privacyStatus"], "|", q, "video(s) | https://www.youtube.com/playlist?list="+x["id"])
def main():
    e = {k: os.environ.get(k, "").strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    if not all(e.values()): print("Chaves do YouTube ainda nao configuradas. Nada a fazer."); return
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload as M
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=e["YT_REFRESH_TOKEN"], client_id=e["YT_CLIENT_ID"], client_secret=e["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token"))
    c = yt.channels().list(part="snippet,brandingSettings,status", mine=True).execute().get("items", []); nome = c[0]["snippet"]["title"] if c else "nenhum"
    if CANAL not in nome.lower().replace(" ", ""): raise SystemExit(f"A chave abre '{nome}', nao o canal certo. Nada foi feito.")
    longo = c[0]["status"].get("longUploadsStatus"); print("Canal OK:", nome, "| videos longos (telefone verificado):", longo)
    try:
        b = c[0]["brandingSettings"]; k = b.setdefault("channel", {}); mudou = False
        troca = (os.environ.get("ORDEM") or open("publicar.txt").read()).split()[0] in ("bio", "limpar")   # so 'bio' troca um texto que ja existe
        for campo, valor in (("description", BIO), ("keywords", CHAVES)):
            if not k.get(campo) or (troca and campo == "description" and k[campo] != valor): k[campo] = valor; mudou = True
        if not (b.get("image") or {}).get("bannerExternalUrl"):
            b["image"] = {"bannerExternalUrl": yt.channelBanners().insert(media_body=M("banner.jpg", mimetype="image/jpeg")).execute()["url"]}; mudou = True
        if mudou: yt.channels().update(part="brandingSettings", body={"id": c[0]["id"], "brandingSettings": b}).execute()
        d = yt.channels().list(part="snippet,brandingSettings", id=c[0]["id"]).execute()["items"][0]; igual = lambda x: (x or "").split() == BIO.split()
        print("Canal: bio e banner conferidos. Trocou agora:", mudou, "| bio igual ao arquivo:", igual(d["brandingSettings"]["channel"].get("description")), "| publica:", igual(d["snippet"].get("description")))
    except Exception as x: print("Canal nao preenchido:", x)
    ordem = (os.environ.get("ORDEM") or open("publicar.txt").read()).split()
    if ordem[0] in ("conferir", "bio"): return
    if ordem[0] == "limpar": limpar(yt, c[0]["id"]); return
    if ordem[0] == "playlists": playlists(yt, c[0]["id"]); return
    if ordem[0] == "comentar": 
        try: playlists(yt, c[0]["id"])   # abre a playlist da Station que acabou de estrear
        except Exception as x: print("Playlists:", x)
        try: comentar(yt, c[0]["id"])
        except Exception as x:
            if "insufficient" not in str(x).lower(): raise
            print("Falta a permissao de comentarios (youtube.force-ssl). Nada foi comentado.")
        return
    if ordem[1] == "texto":   # 'NN texto IDDOVIDEO': troca so a historia na descricao, sem mexer no resto
        import json
        i = yt.videos().list(part="snippet", id=ordem[2]).execute()["items"][0]["snippet"]; h = json.load(open(f"videos/{ordem[0]}/video.json"))["historia"]
        if i["channelId"] != c[0]["id"] or "\n\nTRACKLIST" not in i["description"]: raise SystemExit("Video errado ou sem tracklist. Nada foi alterado.")
        n = {k: i[k] for k in ("title", "tags", "categoryId", "defaultLanguage") if k in i}; n["description"] = __import__("inscricao").com_link(h+i["description"][i["description"].index("\n\nTRACKLIST"):])
        yt.videos().update(part="snippet", body={"id": ordem[2], "snippet": n}).execute(); print("Texto trocado:", ordem[2]); return
    if ordem[1] == "cancelar":   # so vale para video ainda privado, deste canal, e que nao seja o atual da Station
        import json
        i = yt.videos().list(part="snippet,status", id=ordem[2]).execute().get("items", [])
        if not i or i[0]["snippet"]["channelId"] != c[0]["id"] or i[0]["status"]["privacyStatus"] != "private": raise SystemExit("Video nao encontrado, de outro canal ou ja publico. Nada foi alterado.")
        if json.load(open(f"videos/{ordem[0]}/video.json")).get("id") == ordem[2]: raise SystemExit("Este e o video atual da Station. Nada foi alterado.")
        yt.videos().update(part="status", body={"id": ordem[2], "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}).execute()
        for l in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", []):
            for x in yt.playlistItems().list(part="id", playlistId=l["id"], videoId=ordem[2]).execute().get("items", []): yt.playlistItems().delete(id=x["id"]).execute(); print("Saiu da playlist:", l["snippet"]["title"])
        for vid in (ordem[2], json.load(open(f"videos/{ordem[0]}/video.json")).get("id")):
            d = yt.videos().list(part="snippet,status,contentDetails", id=vid).execute()["items"][0]; print("Conferido:", vid, d["status"]["privacyStatus"], "| estreia:", d["status"].get("publishAt", "nenhuma"), "|", d["contentDetails"]["duration"], d["status"]["uploadStatus"])
        return
    if longo != "allowed": raise SystemExit("Telefone do canal ainda nao verificado: o YouTube recusaria um video de 2 horas.")
    from gerar import gerar
    n, modo = ordem; v = gerar(n)
    s = {"privacyStatus": "public" if modo == "publico" else "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if modo not in ("publico", "teste"): s["publishAt"] = modo+":00-03:00"
    q = yt.videos().insert(part="snippet,status", body={"snippet": {"title": v["titulo"], "description": __import__("inscricao").com_link(v["descricao"]), "tags": v["tags"], "categoryId": "10", "defaultLanguage": "en"}, "status": s},
        media_body=M("video.mp4", mimetype="video/mp4", chunksize=16 << 20, resumable=True))
    r = None
    while r is None: _, r = q.next_chunk(num_retries=5)
    print("Enviado:", modo, "https://youtu.be/"+r["id"])
    for t in range(6):
        try: yt.thumbnails().set(videoId=r["id"], media_body=M(f"videos/{n}/capa.jpg", mimetype="image/jpeg")).execute(); print("Capa enviada."); break
        except Exception as x: print("Capa:", x); time.sleep(30*(t+1))
    if modo != "teste":
        try: playlists(yt, c[0]["id"], (n, r["id"]))
        except Exception as x: print("Playlists:", x)
if __name__ == "__main__": main()
