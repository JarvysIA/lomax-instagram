# Vídeos do sistema — lote 3 — roteiro segundo a segundo

Gravações do **Lomax CRM funcionando de verdade**, no ambiente de TESTES, com empresas fictícias (Oficina do Carlos,
Clínica Vitalis e a loja Flor de Maria). Nenhum dado real e nenhuma mensagem para número de verdade: os "clientes"
escrevem pelo webhook de testes e o que o sistema envia vai para um WhatsApp de mentira.

- Celular: 390×844 gravado em 3x (**1170×2532**), MP4 H.264, 30 fps. Computador: **1920×1080**.
- Todo vídeo tem **3 s parados no começo e 3 s parados no fim** (para entrada e saída de legenda).
- O círculo branco é o toque do dedo; no computador, a seta do mouse.
- A coluna "tempo" é o instante **do vídeo** (minuto:segundo,décimo) em que a coisa acontece — é por ela que se
  sincroniza legenda e narração. Num toque, é o instante em que o círculo aparece; numa coisa que o sistema faz
  sozinho (chegou mensagem, o Agente respondeu), é quando ela aparece na tela.
- Sem áudio: os vídeos são mudos.
- Onde diz "espera encurtada": o sistema de testes demorou mais do que o vídeo mostra, com a tela parada, e o excesso
  foi cortado. Nada do que aparece foi acelerado.

## 01_ia_domingo.mp4 — Domingo, loja fechada: a cliente pergunta preço e tamanho e o Agente de IA responde com a tabela da loja

**20.2 s** · 1170×2532 · Flor de Maria · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,2 | começo — 3 s parados |
| 0:03,2–0:04,4 | domingo à tarde, loja fechada. Lista de conversas |
| 0:04,4–0:06,2 | uma cliente escreve perguntando o preço e o tamanho do vestido |
| 0:06,2–0:12,1 | abre a conversa: a pergunta da cliente |
| 0:12,1–0:17,2 | o Agente de IA responde sozinho, com a tabela da loja: o vestido, os tamanhos, o preço e o pagamento |
| 0:17,2–0:20,2 | fim — 3 s parados |

- Gravada num DOMINGO de verdade: a data que aparece na conversa é a do dia da gravação. A loja fictícia não abre aos domingos (o expediente cadastrado é de segunda a sábado), e por isso o Agente de IA, ligado no modo “fora do horário”, atendeu. Nada foi alterado no cadastro para a gravação.
- A resposta é a do Agente de IA DE VERDADE da loja fictícia (“Flora”), com a tabela dela: o vestido, os tamanhos, o preço e a forma de pagamento saem do cadastro. Não é texto colado.
- O relógio da tela (começo da tarde): a empresa fictícia foi posta num fuso onde era domingo à tarde de verdade naquele instante. A gravação foi feita no domingo, 29/11/2026, à noite no horário de Brasília.
- Nos testes, a espera de 20 s que o Agente faz antes de responder foi pulada. A cliente é fictícia e escreve pelo webhook de testes.
- Espera encurtada: "o Agente de IA responder" levou 14.2 s de verdade nos testes; no vídeo aparecem 4 s (a tela estava parada nesse intervalo).

## 02_agendar_pelo_card.mp4 — O atendente marca um horário pelo card e o horário aparece na Agenda

**27.7 s** · 1170×2532 · Oficina do Carlos · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:04,3 | conversa com o Marcelo: ele pediu um horário para amanhã cedo |
| 0:04,3–0:06,0 | toca no ícone do card: abre o card do atendimento |
| 0:06,0–0:08,8 | toca em “Agendar”: a janela já vem com o dia de amanhã, às 09:00 |
| 0:08,8–0:11,5 | escreve o serviço: “Troca de óleo” |
| 0:11,5–0:15,3 | toca em Salvar: “Agendamento criado.” — o card foi sozinho para “Agendado” |
| 0:15,3–0:18,2 | fecha o card: a conversa já mostra “Agendado” |
| 0:18,2–0:20,0 | volta e abre a Agenda: o dia de hoje |
| 0:20,0–0:24,7 | toca em “Próximo”: amanhã, às 09:00, a troca de óleo do Marcelo |
| 0:24,7–0:27,7 | fim — 3 s parados |

- Tudo é feito pela tela, como a atendente faria: o ícone do card na conversa, o botão “Agendar”, o serviço digitado e “Salvar”. A janela de agendar já abre com o dia seguinte, às 09:00, por 1 hora.
- Ao salvar, o sistema move o card para a etapa “Agendado” sozinho e o horário passa a aparecer na Agenda. O selo “Confirmação agendada” quer dizer que a mensagem de confirmação vai sair sozinha na véspera.
- A Agenda abre no dia de hoje (com um horário que já estava marcado) e a atendente toca em “Próximo” para ver o dia seguinte.
- O teclado do celular não aparece na gravação. Os clientes e as conversas são fictícios, montados no banco de testes.
- Espera encurtada: "o aviso verde sumir de cima do botão de fechar" levou 4.2 s de verdade nos testes; no vídeo aparecem 2.6 s (a tela estava parada nesse intervalo).

## 03_painel_de_manha.mp4 — O dono abre o Painel de manhã e vê os números do dia anterior

**17.3 s** · 1170×2532 · Oficina do Carlos · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:03,8 | de manhã cedo, antes de abrir: o dono pega o celular (lista de conversas) |
| 0:03,8–0:06,3 | toca em “Painel”: abre nos últimos 30 dias |
| 0:06,3–0:09,2 | toca em “Personalizado”: aparecem as datas “De” e “Até” |
| 0:09,2–0:14,3 | põe a data de ontem nos dois campos: os números do dia anterior — 8 clientes novos, 5 agendados, 2 concluídos e 1 perdido |
| 0:14,3–0:17,3 | fim — 3 s parados |

- O Painel não tem um botão “Ontem”: os períodos são Hoje, 7 dias, 30 dias, Este mês e Personalizado. Para ver só o dia anterior, o dono toca em “Personalizado” e põe a data de ontem nos dois campos — é o que o vídeo mostra.
- Os campos de data são os do próprio celular: no vídeo o toque aparece e a data muda, sem a roleta do aparelho.
- Os números são calculados pelo sistema em cima dos atendimentos fictícios de ontem: 8 clientes novos, 5 deles agendados (ou já concluídos), 2 concluídos com valor e 1 perdido. Mais abaixo, na mesma tela (fora do vídeo), a tabela “Por atendente” divide esses números por pessoa.
- Quem está logado é o dono (perfil Administrador), que vê a empresa inteira. Um atendente, no mesmo Painel, vê só os números dele.
- O relógio: durante a gravação a empresa fictícia foi posta num fuso onde era de manhã cedo, antes de a oficina abrir.

## 04_atendente_novo.mp4 — O administrador cadastra um atendente novo e ele entra com o próprio login, sem senha compartilhada

**29.0 s** · 1170×2532 · Clínica Vitalis · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,5 | começo — 3 s parados (na tela: celular da administradora: Configurações) |
| 0:03,5–0:06,2 | toca em “Usuários”: a equipe da clínica |
| 0:06,2–0:07,9 | toca em “Adicionar usuário”: a senha provisória já vem gerada |
| 0:07,9–0:10,0 | escreve o nome da atendente |
| 0:10,0–0:11,7 | escreve o e-mail dela (o perfil “Atendente” já vem escolhido) |
| 0:11,7–0:14,8 | toca em “Criar”: a Larissa já aparece na lista, como Atendente |
| 0:14,8–0:16,0 | CORTE — celular da Larissa: a tela de entrada do sistema |
| 0:16,0–0:18,3 | digita o e-mail dela |
| 0:18,3–0:19,5 | digita a senha dela (aparece em bolinhas) |
| 0:19,5–0:22,8 | toca em “Entrar”: as conversas da clínica, no login dela |
| 0:22,8–0:26,0 | abre uma conversa: embaixo, “Assinando como Larissa Campos” |
| 0:26,0–0:29,0 | fim — 3 s parados |

- São dois celulares, com um corte seco entre eles: primeiro o da administradora (Dra. Marina), depois o da atendente nova (Larissa), que começa na tela de entrada, sem ninguém logado.
- O usuário é criado de verdade pelo sistema, com perfil “Atendente” (o perfil que já vem escolhido) e uma senha provisória que o próprio sistema gera e mostra na janela de criação, para a administradora passar à pessoa — a do vídeo é de um usuário fictício, apagado logo depois da gravação.
- Na segunda parte, a Larissa digita o e-mail e a senha dela (a senha aparece em bolinhas) e entra. Dali em diante tudo o que ela enviar sai com o nome dela: a conversa mostra “Assinando como Larissa Campos”. Depois ela pode trocar a senha provisória em Mais → Alterar senha.
- O e-mail larissa@example.com é de um domínio reservado para exemplos. O sistema não manda e-mail ao criar o usuário.
- A empresa fictícia é isenta de cobrança, por isso a tela de Usuários não mostra a linha de vagas. Numa empresa cliente aparece “Vagas: N contratadas · N em uso · N livres”: o plano inclui 2 usuários, e cada usuário a mais é uma vaga extra.
- O teclado do celular não aparece na gravação.

## 05_cadastro_novo.mp4 — Cadastro novo pelo celular (1 de 2): da página de cadastro até a conta criada

**28.3 s** · 1170×2532 · Studio Bela Pele (criada no vídeo) · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,2 | começo — 3 s parados |
| 0:03,2–0:05,2 | a página de cadastro do Lomax, no celular: “Comece seus 30 dias grátis” |
| 0:05,2–0:08,4 | passo 1, “Sua empresa”: escolhe “Sou pessoa física” |
| 0:08,4–0:09,5 | preenche o nome, o CPF e o nome do negócio |
| 0:09,5–0:13,5 | toca em “Continuar”: passo 2, “Seu acesso” |
| 0:13,5–0:14,5 | preenche o celular com WhatsApp, o e-mail e a senha, e aceita os termos |
| 0:14,5–0:17,0 | toca em “Enviar código no WhatsApp”: passo 3, “Confirme seu WhatsApp” |
| 0:17,0–0:18,4 | digita o código de 6 números que chegou no WhatsApp dela |
| 0:18,4–0:22,9 | toca em “Confirmar e criar minha conta”: “Conta criada. Bem-vindo ao Lomax!”, com o fim do teste grátis |
| 0:22,9–0:25,3 | toca em “Conectar o WhatsApp”: já dentro do sistema, na tela de conectar (pelo código ou pelo QR Code) |
| 0:25,3–0:28,3 | fim — 3 s parados |

- A cena 5 (“cadastro novo pelo celular até a primeira conversa chegar”) sai em DOIS vídeos, porque o fluxo inteiro passa de 40 segundos e o padrão é até 30 s por vídeo: este mostra o cadastro; o seguinte (05_primeira_conversa) continua exatamente daqui, conectando o WhatsApp até a primeira conversa.
- O cadastro é feito DE VERDADE no ambiente de testes: a página é a mesma de produção e, ao confirmar, o sistema cria a empresa (em teste grátis de 30 dias), o login e o funil padrão. A empresa, a pessoa e os dados são inventados, e tudo é apagado depois da gravação.
- Para caber em 30 segundos, cada campo é preenchido de uma vez quando é tocado (como o preenchimento automático do celular), em vez de letra por letra. O teclado do celular não aparece.
- O código de 6 números: em produção ele chega pelo WhatsApp do celular informado (outro aplicativo, fora do vídeo). Nos testes o código não é enviado a ninguém; a pessoa da gravação só o digita.
- O aviso de cookies, que aparece na primeira visita à página, foi respondido antes de a gravação começar (“Só os necessários”); nenhum pixel de anúncio foi disparado por este cadastro fictício.
- O CPF que aparece (123.456.789-09) é o número de exemplo usado em manuais; o celular e o e-mail também são inventados (o e-mail é de um domínio reservado para exemplos).
- O relógio e a data da tela são os do fuso em que a empresa fictícia foi posta para ser de manhã na hora da gravação: por isso a data que aparece pode estar um dia à frente da data real em que o vídeo foi gravado (27/11/2026).
- No fim, o botão “Conectar o WhatsApp” leva para dentro do sistema, já com a conta nova logada: a tela de conectar mostra as duas opções, pelo código ou pelo QR Code.
- Espera encurtada: "o sistema abrir na tela de conectar" levou 3.4 s de verdade nos testes; no vídeo aparecem 1.6 s (a tela estava parada nesse intervalo).

## 05_primeira_conversa.mp4 — Cadastro novo pelo celular (2 de 2): conecta o WhatsApp e a primeira conversa chega

**25.7 s** · 1170×2532 · Studio Bela Pele (a conta do vídeo 1) · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,2 | começo — 3 s parados |
| 0:03,2–0:03,7 | a conta nova, na tela de conectar: nenhum WhatsApp conectado ainda |
| 0:03,7–0:04,8 | toca em “Conectar pelo código”: a tela pede o número do WhatsApp da empresa |
| 0:04,8–0:06,1 | informa o número com DDD |
| 0:06,1–0:12,0 | toca em “Gerar código”: aparece o código para digitar no WhatsApp do celular |
| 0:12,0–0:14,8 | o código foi digitado no celular: a tela avisa sozinha “WhatsApp conectado!” |
| 0:14,8–0:19,0 | fecha o aviso e abre “Conversas”: ainda vazia |
| 0:19,0–0:20,4 | a primeira conversa chega: uma cliente escreve para o WhatsApp da empresa |
| 0:20,4–0:22,7 | abre a conversa: a mensagem da cliente, pronta para responder |
| 0:22,7–0:25,7 | fim — 3 s parados |

- Continuação do vídeo 05_cadastro_novo: a mesma pessoa, na conta que acabou de criar (para este vídeo o cadastro foi refeito do mesmo jeito, fora da gravação).
- A conexão do WhatsApp é SIMULADA, como no vídeo 08 do lote 1: nenhum WhatsApp de verdade foi pareado. O número é o celular fictício do cadastro, o código LMX7-K2P9 é inventado e o “conectou” foi marcado no banco de testes. As telas, os textos, a contagem do código e a janela “WhatsApp conectado!” são os do sistema de verdade.
- A parte de digitar o código no WhatsApp do celular não aparece (acontece em outro aplicativo): depois que o código surge na tela, o vídeo mostra a tela avisando sozinha que conectou.
- A janela “WhatsApp conectado!” diz que o sistema está trazendo as conversas dos últimos 30 dias: numa conexão de verdade elas vão chegando; aqui não há celular, então a lista começa vazia.
- A primeira conversa é de uma cliente fictícia, que escreve pelo webhook de testes. Ela entra sozinha na lista, com o selo “Novo” (já é um card no funil).
- O relógio e a data da tela são os do fuso em que a empresa fictícia foi posta para ser de manhã na hora da gravação: por isso a data que aparece pode estar um dia à frente da data real em que o vídeo foi gravado (27/11/2026).
- O número é preenchido de uma vez quando o campo é tocado (como no vídeo 1). O teclado do celular não aparece na gravação.
- Espera encurtada: "o código aparecer" levou 14.9 s de verdade nos testes; no vídeo aparecem 1.5 s (a tela estava parada nesse intervalo).
- Espera encurtada: "o WhatsApp conectar" levou 14.5 s de verdade nos testes; no vídeo aparecem 2 s (a tela estava parada nesse intervalo).

## 06_tabela_de_precos.mp4 — A empresa cadastra a tabela de preços do Agente de IA pela planilha, e ele responde com ela

**29.1 s** · 1170×2532 · Clínica Vitalis · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,2 | começo — 3 s parados |
| 0:03,2–0:04,0 | Configurações → Agente de IA → Tabela de preços |
| 0:04,0–0:06,1 | desliza até “Importar planilha” |
| 0:06,1–0:07,7 | escolhe a planilha de preços: 4 linhas lidas |
| 0:07,7–0:11,1 | toca em “Ver o que muda”: o sistema mostra o que entra e o que muda, antes de gravar |
| 0:11,1–0:12,7 | toca em “Importar”: “Planilha importada.” |
| 0:12,7–0:17,2 | volta para as conversas |
| 0:17,2–0:18,4 | uma paciente escreve perguntando o preço da limpeza |
| 0:18,4–0:23,4 | abre a conversa: a pergunta da paciente |
| 0:23,4–0:26,1 | o Agente de IA responde sozinho, já com o preço novo da planilha: R$ 199,90 |
| 0:26,1–0:29,1 | fim — 3 s parados |

- Os preços do Agente de IA entram pela planilha (CSV ou Excel): a tela mostra antes o que vai mudar (“Ver o que muda”) e só depois importa. Não há cadastro de preço um a um nesta tela; depois de importado, cada preço pode ser corrigido ali mesmo.
- A clínica fictícia já usava o Agente (ele responde sozinho sobre consulta, limpeza e clareamento). A planilha do vídeo atualiza esses preços — a limpeza passa de R$ 180,00 para R$ 199,90 — e acrescenta um serviço novo. Logo depois, a resposta do Agente já sai com o preço novo: é a resposta DE VERDADE dele, não texto colado.
- Para uma empresa que está começando: um serviço novo na tabela começa com o Agente só sugerindo a resposta para a equipe; ele passa a responder sozinho depois de 12 sugestões enviadas sem mudança. Por isso o vídeo mostra uma empresa que já passou por essa fase.
- A escolha do arquivo abre o seletor de arquivos do próprio celular: no vídeo o toque aparece e o arquivo já vem escolhido.
- Nos testes, a espera de 20 s que o Agente faz antes de responder foi pulada. A paciente é fictícia e escreve pelo webhook de testes.
- Espera encurtada: "o Agente de IA responder" levou 16.4 s de verdade nos testes; no vídeo aparecem 3 s (a tela estava parada nesse intervalo).

## 07_visibilidade_por_equipe.mp4 — Visibilidade por equipe: o financeiro não vê as conversas de vendas

**26.3 s** · 1170×2532 · Flor de Maria · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:05,6 | celular da Letícia (equipe de Vendas): as conversas do funil “Vendas” |
| 0:05,6–0:09,6 | escolhe “Todos os funis”: continuam só as de Vendas — nenhuma do Financeiro |
| 0:09,6–0:12,1 | CORTE — celular da Sônia (equipe do Financeiro): as conversas do funil “Financeiro” |
| 0:12,1–0:15,6 | escolhe “Todos os funis”: continuam só as do Financeiro — nenhuma de Vendas |
| 0:15,6–0:19,7 | toca em “Funil”: o funil do Financeiro, com os atendimentos dela |
| 0:19,7–0:23,3 | escolhe o funil “Vendas”: para ela, vazio — nenhum card em nenhuma etapa |
| 0:23,3–0:26,3 | fim — 3 s parados |

- São dois celulares, com um corte seco entre eles: primeiro o da Letícia (equipe de Vendas), depois o da Sônia (equipe do Financeiro). As duas têm o perfil “Atendente”, na mesma empresa e no mesmo número de WhatsApp.
- A empresa fictícia tem dois funis (“Vendas” e “Financeiro”), cada um com a sua equipe, e o recurso “Visibilidade restrita” ligado. Com ele, quem não é administrador vê só os clientes que são dele e os que estão na fila do funil da equipe dele. A dona da loja (Administradora) continua vendo tudo.
- Nada é escondido pela gravação: é o sistema que não entrega à Sônia as conversas e os cards de Vendas (e à Letícia os do Financeiro). Mesmo escolhendo “Todos os funis”, cada uma continua vendo só o que é da equipe dela; e o funil “Vendas”, que a Sônia consegue escolher na lista, aparece vazio para ela.
- A conversa da Lívia, sem atendente, está na fila do funil Financeiro: por isso a Sônia a vê (com o aviso de 1 mensagem não lida).
- A lista “Funil” é uma caixa de escolha do celular: no vídeo o toque aparece e o valor muda, sem a roleta do aparelho.
- Os clientes e as conversas são fictícios, montados no banco de testes.

## 08_mensagem_programada.mp4 — Mensagem agendada pelo card: a atendente escreve, escolhe a data e a hora, e a mensagem sai no horário marcado

**24.8 s** · 1170×2532 · Oficina do Carlos · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,2 | começo — 3 s parados |
| 0:03,2–0:03,7 | conversa com o Marcelo: a atendente combinou de avisar quando o carro ficar pronto, às 15:00 |
| 0:03,7–0:05,3 | toca no ícone do card: abre o card do atendimento, com “Mensagens programadas” |
| 0:05,3–0:07,2 | toca em “Programar”: a janela de programar mensagem |
| 0:07,2–0:10,2 | escreve a mensagem |
| 0:10,2–0:11,5 | escolhe a hora: 15:00 |
| 0:11,5–0:12,8 | escolhe a data: hoje |
| 0:12,8–0:16,9 | toca em “Programar”: “Programada para…” — o card mostra “Sai em … 15:00” |
| 0:16,9–0:19,9 | fecha o card e deixa a conversa aberta |
| 0:19,9–0:21,8 | 15:00: a mensagem programada sai sozinha e aparece na conversa |
| 0:21,8–0:24,8 | fim — 3 s parados |

- A mensagem é programada DE VERDADE pela tela (card → “Programar”) e sai sozinha no horário marcado: nada foi adiantado no banco. A gravação esperou de verdade os minutos entre programar e o horário marcado, com a conversa aberta; o vídeo corta essa espera (a tela está parada) e por isso o relógio da barra do celular pula para a hora marcada.
- A janela de programar abre com “amanhã, às 09:00” e atalhos (Amanhã, Em 7 dias, Em 10 dias, Em 30 dias). No vídeo a atendente troca para a data de hoje e a hora combinada com o cliente. Os campos de data e hora são os do próprio celular: o toque aparece e o valor muda, sem a roleta do aparelho.
- A opção “Cancelar se o cliente responder antes” já vem ligada: se o cliente escrever antes do horário, a mensagem programada é cancelada sozinha e a equipe é avisada.
- Quem envia é a rotina de automações do sistema, que em produção passa a cada 2 minutos (a mensagem sai em até 2 minutos depois do horário). Na gravação essa rotina também foi chamada no minuto marcado, para a mensagem sair na hora exata.
- A mensagem é escrita com o teclado de verdade, mas depressa (a janela refaz a prévia a cada letra).
- O teclado do celular não aparece na gravação. O cliente e a conversa são fictícios; a mensagem enviada vai para um WhatsApp de mentira.
- Espera encurtada: "o aviso verde sumir de cima do botão de fechar" levou 2.9 s de verdade nos testes; no vídeo aparecem 1.8 s (a tela estava parada nesse intervalo).
- Espera encurtada: "chegar o horário marcado (15:00) e a mensagem sair" levou 252.8 s de verdade nos testes; no vídeo aparecem 1.7 s (a tela estava parada nesse intervalo).

