# Guia do Ambient Alone (ler antes de cada Station nova)

Pedido do Cris em 27/12/2026. Referencia: canal Ambient Outpost (UCdCdZg90LAvxLWpl-yEj0Og).

## Verdade sempre
- A musica e feita com IA (Suno) e a imagem nasce em IA. Nunca escrever "no AI", "handmade", "composed by hand", "recorded" ou algo que de a entender isso.
- Pedido do Cris em 27/12/2026: nao escrever mais "made with AI" nas descricoes, playlists, bios nem Shorts. O selo oficial das plataformas continua: no YouTube, containsSyntheticMedia = True; no TikTok, marcado como IA (regra delas para cena realista feita com IA). Se alguem perguntar nos comentarios, nunca negar.
- So citar na descricao sons que estao mesmo no video. Radio so a partir da Station 03.

## Som (Station 03 em diante)
- No video.json: "camadas": ["vento", "radio"]. O robo baixa a musica, deixa o vento mais presente e poe o radio distante (radio.ogg, feito por camadas.py, sem Suno).
- Musica: drone, guitarra lenta, sem batida, sem voz, sem coro. O ambiente tem que aparecer, a musica nao cobre.
- Chuva: so quando a cena tiver chuva. Precisa de uma camada nova, bem realista.
- As Stations 01 e 02 ja foram montadas sem essas camadas: nao mexer. (A 02 usa so o vento mais alto: "vento_db": -9 no video.json.)

## Imagem (cena original, no mesmo clima)
Referencia de estilo, nunca copia: nao usar a imagem dele, nem refazer a mesma cena, titulo ou letreiro.
1. Escala: um abrigo minusculo e aceso perto de uma estrutura gigantesca.
2. Uma cor fria domina a cena; o calor vem da janela ou do painel. Pontos vermelhos de sinalizacao ao longe. O gigante pode ter uma cor quente gasta, como ferrugem, com o resto da cena frio (aprovado pelo Cris em 30/12/2026).
3. Concreto, ferrugem, gelo, neblina, agua ou neve. Foto de cinema, nada de desenho.
4. Dois pontos de vista, alternando: de fora (abrigo e gigante) e de dentro (mesa com monitores antigos e janela).
5. Espaco limpo no ceu para um titulo curto, de 2 a 3 palavras.
6. Movimento realista: ver "Padrao de realismo". Sem pessoas.
- Nunca usar imagem criada no Suno. Perguntar antes de gastar creditos do vidIQ.

Ideias originais para as proximas:
- 03, de dentro: posto de escuta, radio valvulado aceso, janela congelada, e la fora uma parede de gelo com uma fenda iluminada.
- 04, de fora: vagao de trem parado e aceso na neve, sob um viaduto de concreto que some na neblina.
- 05, de dentro: cabine de farol na tempestade, com a silhueta de um navio enorme encalhado.

## Padrao de realismo (pedido do Cris em 27/12/2026: "bem elevado, sem gambiarra")
- Nenhuma cena sai com menos movimento que a Station 01. O que o vento toca se mexe o tempo todo, sem trechos parados. O que e de concreto ou metal nao se mexe nem deforma.
- PADRAO, sem gastar creditos: imagem animada em 3D (Three.js), como a Station 01. Por isso, preferir cenas que aceitam bem isso: mar, neve, nevoa, luzes, vista de dentro com janela. Evitar arvores grandes em destaque: distorcer a foto nao convence.
- SO NA DIFICULDADE: video gerado no vidIQ (MiniMax H3, 2K, 15 s, 330 creditos em 27/12/2026), com a nossa imagem no comeco e no fim. Sempre perguntar ao Cris antes de gastar. Foi o caso da Station 02 (receita em cenas/02-video).
- Receita do 2K: camera parada no pedido; descartar os segundos parados perto do fim; costurar os quadros em que as arvores coincidem ate dar cerca de 1 minuto (seq.py e monta.py); nevasca 3D por cima (m.js); versao em pe tirada do 2K (m-tiktok.js).
- Antes de publicar: amostra com som para o Cris aprovar, conferir a emenda do laco, a antena e o abrigo firmes, e a versao em pe.
- 5 musicas por video, 1 video por semana (decidido em 26/12/2026).

## Acompanhar
Anotar em TENDENCIAS.md o que esta funcionando no Ambient Outpost. Mudar este guia so quando os dados mostrarem algo novo.

## Playlists (pedido do Cris em 27/12/2026)
- Uma playlist por Station, com o nome "Station NN: Titulo | Dark Ambient Music". O robo cria sozinho ao publicar; fica privada ate a estreia e abre na segunda, na rodada das 12:37.
- Depois de publicar, gravar o "id" do video no video.json: sem ele a playlist nao abre sozinha.

## Historia na tela (aprovado pelo Cris em 27/12/2026)
- Todo video do YouTube, da Station 02 em diante: titulo "STATION NN" no comeco e depois 4 ou 5 frases curtas, uma por vez, com fade suave, dos 14 aos 44 segundos. Depois some tudo e fica so a cena.
- O texto resume a "historia" do video.json, continua a Station anterior e descreve o que se ve na cena. So em ingles.
- Receita: cenas/02-video/historia.py (letreiros) e historia.sh (montagem da intro.mp4, com os mesmos parametros do loop.mp4).
- O video atual de cada Station e o "id" do video.json. Station 02: IR8HIkGRk_s (com historia na tela, substituiu psFbQ1n5_bY em 27/12/2026).

## Roteiro para prender e fidelizar (aprovado pelo Cris em 27/12/2026, da Station 03 em diante)
1. Misterio antes do titulo: a primeira frase entra aos 3 segundos; o titulo vem depois. (Substitui o "14 a 44 segundos", que vale so para a Station 02.)
2. "You" e o personagem: quem assiste vive a historia.
3. Cada video responde uma pergunta e abre outra. A ultima frase aponta para a proxima Station.
4. Encontro marcado: a descricao termina com a data da proxima Station, so quando a data estiver decidida. O "comentario" do video.json pede um palpite sobre o misterio.
5. A historia tem que combinar com a cena e com o som (na 03 o radio aparece e toca).

Fio da temporada:
- 03, posto de escuta: a letra no diario e sua.
- 04, vagao na neve: ha um lugar reservado no seu nome.
- 05, farol: o sinal que voce segue sai da sua propria voz (na historia; a musica continua sem voz).

Textos aprovados da Station 03, na tela:
The last entry was in your handwriting. / You had never been here before. / It said: "Watch the light in the ice." / Tonight, the light is on. / The radio whispers one word. Four.
Comentario da 03: If the handwriting is yours, who wrote it? Tell me your theory. The next log opens Monday.

Conferir depois da estreia: retencao da 01 (sem historia na tela) contra a da 02 (com historia) e ajustar pelos numeros.

## Temporadas (aprovado pelo Cris em 29/12/2026)
- Uma historia so, com numeracao corrida: sempre "STATION NN", sem recomecar do 01.
- Season 1: The Last Signal (Stations 01 a 05). O nome entra so na playlist: nao mexer no que ja foi publicado ou agendado.
- Season 2: Cold War Files (Stations 06 a 10). A 06 cai por volta de 01/02/2027, no ritmo de uma por semana.
- Na tela, na Season 2: "STATION NN" e, embaixo, menor, "Cold War Files". Titulo: "NOME DO LUGAR — Dark Ambient Music from a Cold War Station | 2 Hours" (o tempo e o real do video).
- Capa: mesmo layout, com verde de radar como cor da temporada. Na cena, a cor fria segue mandando; o verde aparece em telas e paineis.
- Playlist por temporada, alem da playlist de cada Station. PENDENTE: o robo ainda nao cria a de temporada. O nome dela nao pode comecar com "Station NN".

Fio da Season 2 (pergunta: quem construiu a rede de estacoes, e por que a sua voz esta nela?):
- 06, bunker de arquivo (de dentro): voce acha a sua ficha, datada de 1962. Imagem base em cenas/06/cena.jpg (29/12/2026; nao gerar outra). Mexer: poeira, luz da luminaria, tela, nevoa e reflexos no chao.
- 07, radar na floresta (de fora): ele nunca vigiou o ceu, estava apontado para a Station 01. A antena manda na cena; arvores so ao longe, na nevoa.
- 08, silo de misseis: nao ha missil, so um transmissor.
- 09, base de submarinos: um submarino voltou sem tripulacao, com o diario da Station 03 a bordo. O Ambient Outpost ja tem uma base de submarinos (BLACK HARBOR): cena, angulo, titulo e historia tem que ser outros.
- 10, sala de comando (de dentro): a ultima ordem ainda esta de pe, e quem assinou foi voce.

Regras da Season 2:
- ULTRARREALISTA, no nivel do Ambient Outpost (pedido do Cris em 29/12/2026): foto de cinema, luz natural, materiais com desgaste de verdade (concreto manchado, ferrugem, tinta descascada, gelo, poeira). Nada com cara de desenho, jogo ou 3D. Vale todo o "Padrao de realismo"; o nivel e dele, a cena e sempre nossa.
- Lugares inventados: a descricao diz que lugares e fatos sao ficticios. Lugar real, so com fato conferido.
- Sem bandeiras, simbolos, nomes de governos ou politica. Sem pessoas.

## Shorts no YouTube (aprovado pelo Cris em 27/12/2026)
- Terca, quinta e sabado as 20:00, sozinho (shorts.py e short.py), no nivel das chamadas realistas do King Bale: 28 s, a cena da Station revelando o gigante, a historia palavra por palavra e o convite "Full 2 hours on this channel".
- Toda Station nova precisa de videos/NN/shorts.json com 3 shorts (titulo com #shorts, 4 frases curtas da historia, numero da musica e segundo inicial do tiktok-loop.mp4). Cada um so sai depois da estreia da Station e nunca se repete.
- As frases seguem as mesmas regras: so ingles, "you" e o personagem, nada falso. shorts.txt: desligado, teste ou ligado.

## Link de inscricao (29/12/2026)
O publicar.py ja poe o link de inscricao na 1a linha da descricao dos videos longos (inscricao.py). Nao escrever o link no video.json. O botao sobre os videos vale para o canal todo.
