# Vídeos do sistema — lote 4 — roteiro segundo a segundo

Gravações do **Lomax CRM funcionando de verdade**, no ambiente de TESTES, com empresas fictícias (Oficina do Carlos,
Clínica Vitalis e a loja Flor de Maria; neste lote, também o Bicho Feliz Pet Shop e a Pousada Recanto do Sol). Nenhum dado real e nenhuma mensagem para número de verdade: os "clientes"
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

## 01_ia_pausada.mp4 — A equipe responde e a IA sai da conversa (“A IA está pausada nesta conversa”); depois, “Devolver para a IA”

**24.6 s** · 1170×2532 · Clínica Vitalis · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:04,1 | a paciente perguntou o preço da limpeza e o Agente de IA respondeu sozinho |
| 0:04,1–0:07,4 | a atendente entra na conversa e escreve |
| 0:07,4–0:09,5 | toca em Enviar: a resposta da equipe vai para a paciente |
| 0:09,5–0:11,8 | aparece o aviso: “A IA está pausada nesta conversa porque a equipe respondeu.” |
| 0:11,8–0:15,1 | toca em “Devolver para a IA”: “A IA volta a responder nesta conversa.” |
| 0:15,1–0:18,2 | a paciente faz outra pergunta: o preço do clareamento |
| 0:18,2–0:21,5 | quem responde, de novo, é o Agente de IA: o orçamento do clareamento |
| 0:21,5–0:24,6 | fim — 3 s parados |

- As duas respostas do Agente de IA (“Clara”) são DE VERDADE, com a tabela da clínica fictícia — a da limpeza (que já estava na conversa quando o vídeo começa, enviada minutos antes) e a do clareamento, no fim. Nada é colado.
- A regra da pausa: quando alguém da equipe escreve na conversa, o Agente para de responder ali — durante o expediente, até o fim do dia; fora do expediente, por 30 minutos. O botão “Devolver para a IA” antecipa a volta. O aviso só aparece para a equipe; o cliente não vê nada disso.
- O aviso “A IA está pausada nesta conversa” não aparece no mesmo instante do envio: a tela confere a pausa de minuto em minuto. Na gravação essa espera (tela parada) foi encurtada — veja “Espera encurtada”, abaixo.
- Nesta clínica fictícia o Agente está ligado para atender “sempre” (também no horário comercial). A gravação foi feita com a empresa num fuso onde era horário comercial naquele instante.
- Nos testes, a espera de 20 s que o Agente faz antes de responder (para juntar mensagens seguidas) foi pulada. A paciente é fictícia e escreve pelo webhook de testes; o que a equipe e o Agente enviam vai para um WhatsApp de mentira. O teclado do celular não aparece na gravação.
- Espera encurtada: "o aviso da pausa aparecer na tela" levou 50.4 s de verdade nos testes; no vídeo aparecem 1.6 s (a tela estava parada nesse intervalo).
- Espera encurtada: "o Agente de IA responder" levou 9 s de verdade nos testes; no vídeo aparecem 3 s (a tela estava parada nesse intervalo).

## 02_programada_cancelada.mp4 — Mensagem programada cancelada sozinha: o cliente respondeu antes do horário

**19.6 s** · 1170×2532 · Oficina do Carlos · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:03,7 | conversa com o Gustavo: a atendente combinou de chamá-lo amanhã cedo |
| 0:03,7–0:07,6 | abre o card: a mensagem está programada — “Sai em 18/12 09:00” |
| 0:07,6–0:09,8 | fecha o card |
| 0:09,8–0:11,9 | antes do horário, o cliente responde por conta própria |
| 0:11,9–0:16,6 | abre o card de novo: a programada foi cancelada sozinha — “cancelada: o cliente respondeu em …” |
| 0:16,6–0:19,6 | fim — 3 s parados |

- A mensagem estava programada DE VERDADE para o dia seguinte, às 09:00, com a opção “Cancelar se o cliente responder antes” ligada (ela já vem ligada na janela de programar). Foi programada antes da gravação, pela mesma função que a tela usa, no login da atendente — o vídeo “Mensagem agendada pelo card”, do lote 3, mostra como se programa.
- Quando o cliente escreve antes do horário, o próprio sistema cancela a programada na hora e deixa um aviso no card (“Retorno de … — cancelada: o cliente respondeu em …”), que fica ali até alguém dispensar no “X”. Nada foi mexido no banco para isso acontecer.
- O cliente é fictício e escreve pelo webhook de testes. A gravação foi feita com a empresa num fuso onde era horário comercial naquele instante.
- Espera encurtada: "a mensagem do cliente chegar" levou 1.8 s de verdade nos testes; no vídeo aparecem 1.2 s (a tela estava parada nesse intervalo).

## 03_painel_por_atendente.mp4 — O Painel do dono com a tabela “Por atendente”: quem atendeu, agendou, concluiu e perdeu na semana

**22.3 s** · 1170×2532 · Oficina do Carlos · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,5 | começo — 3 s parados (na tela: fim do dia: o dono pega o celular (lista de conversas)) |
| 0:03,5–0:05,0 | toca em “Painel”: abre nos últimos 30 dias |
| 0:05,0–0:07,3 | toca em “7 dias”: os números da semana |
| 0:07,3–0:13,2 | desce até “Por atendente”: uma linha por pessoa — Juliana Alves, 10 clientes; Diego Martins, 9 clientes; Bruna Costa, 5 clientes |
| 0:13,2–0:19,3 | arrasta a tabela para o lado: o nome fica fixo e aparecem o valor, os perdidos e quem está aguardando resposta |
| 0:19,3–0:22,3 | fim — 3 s parados |

- A tabela “Por atendente” fica no Painel, abaixo dos quadros de números, do “Aguardando resposta da equipe” e do “Em aberto agora”. Ela só aparece quando mais de uma pessoa atende na empresa.
- As colunas: Clientes (atendimentos novos da pessoa no período), Agend. (quantos ela agendou), Concl. (concluídos), Valor (a soma dos concluídos), Perd. (perdidos) e Aguard. (clientes esperando resposta dela AGORA — esta não depende do período).
- No celular a tabela não cabe inteira: ela rola de lado com o nome do atendente fixo, e a própria tela avisa (“Arraste a tabela para o lado para ver todas as colunas.”). No computador as sete colunas aparecem de uma vez.
- Detalhe visual do próprio sistema, visível no fim do vídeo: com a tabela arrastada, o título da primeira coluna encosta no da segunda e lê-se “ATENDENTENTES” (é “ATENDENTE” por cima do fim de “CLIENTES”). Os números das linhas ficam certos.
- Os valores aparecem abreviados no celular (R$ 919 em vez de R$ 919,00). Empresa que não registra valor nos atendimentos não vê a coluna “Valor”, e aí a tabela cabe no celular sem rolar.
- Quem está logado é o dono (perfil Administrador), que vê a empresa inteira. Os atendimentos da semana são fictícios; as contas são feitas pelo sistema.
- O relógio: durante a gravação a empresa fictícia foi posta num fuso onde era fim de tarde.

## 04_ia_pet_shop.mp4 — Pet shop fechado, 21h40: a cliente pede o preço do banho e tosa e o Agente de IA manda o orçamento no modelo da empresa

**20.2 s** · 1170×2532 · Bicho Feliz Pet Shop · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:04,5 | 21h40: o pet shop está fechado. Lista de conversas |
| 0:04,5–0:06,1 | uma cliente nova escreve pedindo o preço do banho e tosa |
| 0:06,1–0:11,6 | abre a conversa: a pergunta da cliente, às 21h40 |
| 0:11,6–0:17,2 | o Agente de IA responde sozinho, com o orçamento no modelo do pet shop: preço por porte, pagamento e o táxi dog |
| 0:17,2–0:20,2 | fim — 3 s parados |

- A resposta é a do Agente de IA DE VERDADE do pet shop fictício (“Mel”), rodando nos testes — não é texto colado. O orçamento sai no MODELO que a empresa cadastrou: o título, o serviço, as três opções de preço (por porte), a forma de pagamento e a frase final do táxi dog. Tudo isso vem do cadastro da empresa (Configurações → Agente de IA).
- A cliente não disse o peso do cachorro; como a tabela tem preço por porte, o Agente mandou as três opções.
- O relógio: durante a gravação a empresa fictícia foi posta num fuso onde eram 21h40 de verdade naquele instante. Para o sistema ela estava fechada (expediente das 8h às 18h), e por isso o Agente — ligado no modo “fora do horário” — atendeu. A barra do celular e a hora das mensagens mostram esse relógio.
- Nos testes, a espera de 20 s que o Agente faz antes de responder (para juntar mensagens seguidas) foi pulada. A cliente é fictícia e escreve pelo webhook de testes.
- Espera encurtada: "o Agente de IA responder" levou 7.5 s de verdade nos testes; no vídeo aparecem 4 s (a tela estava parada nesse intervalo).

## 05_trocar_pessoa_da_vaga.mp4 — Trocar a pessoa da vaga: a atendente que saiu é desativada, a nova entra no lugar e as conversas ficam na empresa

**26.4 s** · 1170×2532 · Clínica Vitalis · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:03,6 | Configurações → Usuários: 3 vagas contratadas, 3 em uso, 0 livres |
| 0:03,6–0:06,0 | desliga a chave da Patrícia, que saiu da clínica: ela fica “Desativado” e a linha de vagas passa a 2 em uso · 1 livre |
| 0:06,0–0:09,0 | toca em “Adicionar usuário” |
| 0:09,0–0:10,0 | escreve o nome e o e-mail da atendente nova (o perfil “Atendente” já vem escolhido) |
| 0:10,0–0:13,5 | toca em “Criar”: a janela “Usuário criado” mostra a senha provisória da Bianca |
| 0:13,5–0:16,6 | toca em “Fechar”: a Bianca na lista, no lugar da Patrícia — de novo 3 em uso · 0 livres |
| 0:16,6–0:19,5 | volta às Conversas: os atendimentos que eram da Patrícia continuam na empresa |
| 0:19,5–0:23,3 | abre uma delas: o histórico inteiro, com as mensagens da Patrícia |
| 0:23,3–0:26,4 | fim — 3 s parados |

- A vaga é da EMPRESA, não da pessoa: desativar quem saiu libera a vaga na hora, e o usuário novo entra nela sem custo a mais. A linha “Vagas” no alto da tela mostra a conta: 3 em uso e 0 livres → 2 em uso e 1 livre → 3 em uso e 0 livres.
- Desativar não apaga nada: a pessoa perde o acesso ao sistema, e as conversas, os agendamentos e o histórico dela continuam na empresa (o vídeo termina numa conversa que a Patrícia atendeu, com as mensagens dela). Dá para reativar depois pela mesma chave.
- O usuário novo é criado de verdade pelo sistema, com perfil “Atendente” e uma senha provisória que o próprio sistema gera e mostra na janela “Usuário criado”, para a administradora passar à pessoa — a do vídeo é de um usuário fictício, apagado logo depois da gravação.
- O e-mail bianca@example.com é de um domínio reservado para exemplos. O sistema não manda e-mail ao criar o usuário.
- As empresas fictícias das gravações são isentas de cobrança, e empresa isenta não mostra a linha “Vagas”. Só para esta cena a clínica fictícia foi posta como empresa pagante com 3 vagas (as 2 do plano + 1 vaga extra); depois da gravação voltou a ser isenta. Nenhuma cobrança foi gerada.
- As conversas que eram da Patrícia continuam com ela como responsável até alguém transferir (pelo card, um a um). A cena não mostra a transferência.
- O teclado do celular não aparece na gravação.

## 06_agenda_semana.mp4 — A Agenda na visão “Semana”: vários horários e, em cada um, o selo da confirmação

**25.2 s** · 1170×2532 · Clínica Vitalis · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:03,6 | a Agenda aberta no dia de hoje: 3 horários |
| 0:03,6–0:05,8 | toca em “Semana”: de domingo a sábado, um dia embaixo do outro (domingo fechado; segunda com quem já compareceu) |
| 0:05,8–0:10,9 | desce: terça e quarta — “Compareceu ✓” em quem já veio |
| 0:10,9–0:16,8 | continua descendo: hoje, com os três horários já confirmados pelos pacientes (“Confirmado ✓”) |
| 0:16,8–0:22,1 | o resto da semana: amanhã tem “Aguardando resposta” e “Quer remarcar”; no sábado a confirmação ainda vai sair (“Confirmação agendada”) |
| 0:22,1–0:25,2 | fim — 3 s parados |

- A Agenda abre no dia de hoje; o botão “Semana” mostra de domingo a sábado. No celular os sete dias ficam um embaixo do outro; no computador viram sete colunas lado a lado.
- Cada dia traz o horário de funcionamento da empresa ao lado da data (ou “Fechado”), e cada agendamento traz a hora, o nome, o serviço e o selo da confirmação.
- Os selos: “Confirmação agendada” (a mensagem de confirmação ainda vai sair, no dia útil anterior), “Aguardando resposta” (saiu e o cliente ainda não respondeu), “Confirmado ✓” (respondeu 1), “Quer remarcar” (respondeu 2), “Sem resposta” (não respondeu até a manhã do horário) e “Compareceu ✓” (a equipe marcou que a pessoa veio).
- A confirmação é enviada sozinha pelo sistema e a resposta do cliente muda o selo sem ninguém mexer. Nesta cena os agendamentos e as situações são fictícios, montados antes de gravar: o vídeo mostra a agenda, não o envio.
- Tocar num agendamento abre os detalhes (remarcar, cancelar, marcar que compareceu); a cena não entra neles.
- O relógio: durante a gravação a empresa fictícia foi posta num fuso onde era horário comercial.

## 07_fora_do_horario.mp4 — Sem o Agente de IA: a mensagem fixa de fora do horário sai sozinha para quem escreve à noite

**20.4 s** · 1170×2532 · Flor de Maria · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,1 | começo — 3 s parados |
| 0:03,1–0:04,5 | 23h10: a loja está fechada e não usa o Agente de IA. Lista de conversas |
| 0:04,5–0:06,3 | uma cliente nova escreve, com a loja fechada |
| 0:06,3–0:12,0 | abre a conversa: a pergunta da cliente, às 23h10 |
| 0:12,0–0:17,4 | a mensagem fixa de fora do horário sai sozinha: o horário da loja e “Amanhã às 09:00 a gente te responde” |
| 0:17,4–0:20,4 | fim — 3 s parados |

- Nesta cena a loja fictícia está SEM o Agente de IA (o recurso foi desligado para a gravação e religado no fim). Quem responde é a “Recepção automática → Fora do horário”, que faz parte do plano: um texto fixo, escrito pela própria empresa em Configurações → Mensagens automáticas.
- O texto da loja é: “Oi{nome_com_virgula} aqui é da Flor de Maria 🌸 Recebemos sua mensagem! Nosso horário é {horario}. {proxima_abertura} a gente te responde.” — o sistema troca {horario} pelo expediente cadastrado e {proxima_abertura} por quando a loja abre de novo (“Amanhã às 09:00”). Como a cliente é nova e ainda não tem nome salvo, o “Oi” sai sem nome.
- A mensagem sai cerca de 20 segundos depois da do cliente (se alguém da equipe responder antes, ela não sai) e no máximo uma vez a cada 12 horas por conversa. Na conversa ela aparece com o selo “Automática · Fora do horário”. Ela não mexe no card: a cliente continua na fila de quem está esperando resposta.
- O relógio: durante a gravação a empresa fictícia foi posta num fuso onde eram 23h10 de verdade naquele instante; para o sistema a loja estava fechada (expediente das 9h às 19h).
- A cliente é fictícia e escreve pelo webhook de testes; o que o sistema envia vai para um WhatsApp de mentira.
- Espera encurtada: "a mensagem fixa de fora do horário sair" levou 17.2 s de verdade nos testes; no vídeo aparecem 4 s (a tela estava parada nesse intervalo).

## 08_pousada_reveillon.mp4 — Madrugada na pousada: “Tem vaga pro Réveillon?” e o Agente de IA responde com a tabela

**20.3 s** · 1170×2532 · Pousada Recanto do Sol · celular

| tempo | o que acontece |
|---|---|
| 0:00,0–0:03,2 | começo — 3 s parados |
| 0:03,2–0:04,4 | 02h40: a recepção da pousada está fechada. Lista de conversas |
| 0:04,4–0:06,0 | de madrugada, um cliente novo pergunta: “Tem vaga pro Réveillon?” |
| 0:06,0–0:11,6 | abre a conversa: a pergunta do cliente, às 02h40 |
| 0:11,6–0:17,3 | o Agente de IA responde sozinho, com o Pacote Réveillon da tabela da pousada: datas, o que inclui, preço por suíte e pagamento |
| 0:17,3–0:20,3 | fim — 3 s parados |

- A resposta é a do Agente de IA DE VERDADE da pousada fictícia (“Luna”), rodando nos testes — não é texto colado. O que ele manda é o “Pacote Réveillon” da tabela que a pousada cadastrou: as datas, o que está incluído, o preço da suíte casal e da suíte família, a forma de pagamento e o horário de check-in.
- O Agente NÃO consulta reservas nem confirma que há vaga: ele responde com a tabela de preços da empresa. Quem confirma a vaga e fecha a reserva é a equipe, de manhã — a conversa fica na lista, com a pergunta e a resposta.
- O relógio: durante a gravação a empresa fictícia foi posta num fuso onde eram 02h40 de verdade naquele instante. Para o sistema a recepção estava fechada (atende todos os dias, das 8h às 20h), e por isso o Agente — ligado no modo “fora do horário” — atendeu. A barra do celular e a hora das mensagens mostram esse relógio.
- Nos testes, a espera de 20 s que o Agente faz antes de responder (para juntar mensagens seguidas) foi pulada. O cliente é fictício e escreve pelo webhook de testes.
- Espera encurtada: "o Agente de IA responder" levou 5.4 s de verdade nos testes; no vídeo aparecem 4 s (a tela estava parada nesse intervalo).

