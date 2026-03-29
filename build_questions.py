#!/usr/bin/env python3
# Gera public/questions.js — conteúdo didático original (não copia DVSA).
import json

def q(en, pt, opts, correct, exp_en, exp_pt):
    oen, opt = zip(*opts)
    return {
        "en": en,
        "pt": pt,
        "options": [{"en": a, "pt": b} for a, b in zip(oen, opt)],
        "correct": correct,
        "explain": {"en": exp_en, "pt": exp_pt},
    }

O = lambda a, b: (a, b)  # option en, pt

Q = []

def add(*args):
    Q.append(q(*args))

add(
    "What does a red triangular sign usually mean?",
    "O que costuma significar um sinal triangular vermelho?",
    [O("Mandatory instruction", "Instrução obrigatória"),
     O("Warning of hazard ahead", "Aviso de perigo à frente"),
     O("Speed camera only", "Só radar"),
     O("Parking allowed", "Estacionamento permitido")],
    1,
    "Red-bordered triangles warn of hazards.",
    "Triângulos com borda vermelha avisam de perigos.",
)

add(
    "What does a red circle sign usually indicate?",
    "O que um sinal circular com borda vermelha costuma indicar?",
    [O("Tourist route", "Rota turística"),
     O("Something you must NOT do", "Algo que você NÃO deve fazer"),
     O("Hazard warning", "Aviso de perigo"),
     O("Recommended speed only", "Só velocidade recomendada")],
    1,
    "Red-ring signs prohibit.",
    "Anel vermelho = proibição.",
)

add(
    "What do blue circular signs usually tell you?",
    "O que sinais circulares azuis costumam dizer?",
    [O("What you must do", "O que você deve fazer"),
     O("National speed limit", "Limite nacional"),
     O("End of motorway", "Fim de motorway"),
     O("No stopping", "Proibido parar")],
    0,
    "Blue circles give positive instructions.",
    "Círculos azuis dão instruções positivas.",
)

add(
    "The typical national speed limit for cars in built-up areas (unless signed otherwise) is:",
    "O limite nacional típico em zona urbana construída (salvo sinal) é:",
    [O("20 mph", "20 mph"),
     O("30 mph", "30 mph"),
     O("40 mph", "40 mph"),
     O("50 mph", "50 mph")],
    1,
    "Common urban limit is 30 mph unless signs say lower.",
    "Limite urbano comum é 30 mph salvo menor sinalizado.",
)

add(
    "The national speed limit for cars on a single carriageway road is usually:",
    "O limite nacional em estrada de uma faixa por sentido é geralmente:",
    [O("50 mph", "50 mph"),
     O("60 mph", "60 mph"),
     O("70 mph", "70 mph"),
     O("80 mph", "80 mph")],
    1,
    "National limit for cars on single carriageways is 60 mph.",
    "Limite nacional para carros em via simples: 60 mph.",
)

add(
    "The national speed limit for cars on a dual carriageway is usually:",
    "O limite nacional em dual carriageway para carros é geralmente:",
    [O("60 mph", "60 mph"),
     O("70 mph", "70 mph"),
     O("50 mph", "50 mph"),
     O("80 mph", "80 mph")],
    1,
    "National limit for cars on dual carriageways is 70 mph unless lower signs.",
    "Dual carriageway: 70 mph para carros, salvo menor sinalizado.",
)

add(
    "On motorways, the national speed limit for cars is usually:",
    "Em motorways, o limite nacional para carros costuma ser:",
    [O("60 mph", "60 mph"),
     O("70 mph", "70 mph"),
     O("80 mph", "80 mph"),
     O("There is no limit", "Não há limite")],
    1,
    "Typically 70 mph unless variable limits apply.",
    "Tipicamente 70 mph, salvo limites variáveis.",
)

add(
    "You see a sign showing 'National speed limit applies'. For cars on a single carriageway this means:",
    "Sinal 'National speed limit applies'. Num single carriageway, para carros:",
    [O("30 mph", "30 mph"),
     O("50 mph", "50 mph"),
     O("60 mph", "60 mph"),
     O("70 mph", "70 mph")],
    2,
    "National limit differs by road type; single carriageway 60 for cars.",
    "Depende do tipo de via; via simples 60 mph para carros.",
)

add(
    "Stopping distance increases mostly because of:",
    "A distância de paragem aumenta sobretudo porque:",
    [O("Larger fuel tanks", "Tanque maior"),
     O("Greater speed — thinking and braking distances increase", "Maior velocidade — tempo de reação e frenagem"),
     O("Power steering", "Direção assistida"),
     O("ABS brakes", "Freios ABS")],
    1,
    "Higher speed greatly increases total stopping distance.",
    "Maior velocidade aumenta muito a distância total de paragem.",
)

add(
    "In good dry conditions, the 'two-second rule' helps you judge:",
    "Em condições secas boas, a 'regra dos 2 segundos' ajuda a julgar:",
    [O("Tyre tread depth", "Sulcos do pneu"),
     O("Safe gap to the vehicle ahead", "Espaço seguro ao veículo da frente"),
     O("Engine oil level", "Nível de óleo"),
     O("When to use fog lights", "Quando usar neblina")],
    1,
    "Pick a fixed point; you should pass it 2+ seconds after the car in front.",
    "Marco fixo: passar 2+ s depois do carro da frente.",
)

add(
    "At a zebra crossing, if a pedestrian is on the crossing, you should:",
    "Na zebra, com pedestre na faixa, deve:",
    [O("Sound the horn", "Buzinar"),
     O("Stop and give way", "Parar e ceder passagem"),
     O("Flash headlights", "Dar farol alto baixo"),
     O("Drive through slowly without stopping", "Passar devagar sem parar")],
    1,
    "Give way to pedestrians on the crossing.",
    "Ceder passagem a pedestres na faixa.",
)

add(
    "You must NOT use a hand-held phone while driving because it:",
    "Não pode usar telefone à mão ao conduzir porque:",
    [O("Saves battery", "Poupa bateria"),
     O("Distracts you and increases crash risk", "Distrai e aumenta risco de acidente"),
     O("Is only illegal on motorways", "Só é ilegal em motorway"),
     O("Damages the speaker", "Estraga o altifalante")],
    1,
    "Hands-free rules also apply in some cases; hand-held is prohibited.",
    "Mão livre tem regras; segurar aparelho é proibido.",
)

add(
    "The hard shoulder on a motorway should be used:",
    "O hard shoulder na motorway deve ser usado:",
    [O("To overtake queues", "Para furar fila"),
     O("To check a map", "Para ver mapa"),
     O("Only in emergency or when signs allow", "Só em emergência ou quando sinal permitir"),
     O("For short rests", "Para descansar pouco")],
    2,
    "Misuse can be illegal and dangerous.",
    "Uso indevido pode ser ilegal e perigoso.",
)

add(
    "Fog lights (front) should be used when:",
    "Faróis de neblina dianteiros quando:",
    [O("It drizzles lightly", "Chuvisco leve"),
     O("Visibility is seriously reduced by fog", "Visibilidade muito reduzida por neblina"),
     O("Driving in town at night", "Cidade à noite"),
     O("Following another car closely", "Seguir muito perto")],
    1,
    "Switch off when visibility improves to avoid dazzling.",
    "Desligue quando melhorar para não ofuscar.",
)

add(
    "A steady red traffic light means:",
    "Semáforo vermelho fixo significa:",
    [O("Stop behind the stop line", "Parar atrás da linha"),
     O("Prepare to go", "Preparar para seguir"),
     O("Turn left only", "Só virar à esquerda"),
     O("Proceed if lane is empty", "Seguir se faixa vazia")],
    0,
    "Red requires a full stop.",
    "Vermelho exige paragem completa.",
)

add(
    "At a pelican crossing, flashing amber means:",
    "Num pelican, âmbar intermitente significa:",
    [O("Accelerate before people move", "Acelerar antes das pessoas se moverem"),
     O("Give way to pedestrians still on the crossing", "Ceder a pedestres ainda na faixa"),
     O("No vehicles may use the road", "Nenhum veículo pode usar a via"),
     O("National speed limit", "Limite nacional")],
    1,
    "Give way while people are on the crossing.",
    "Ceder enquanto houver pessoas na faixa.",
)

add(
    "You should use the rear fog lights when visibility is below about:",
    "Ligar faróis de neblina traseiros quando visibilidade estiver abaixo de cerca de:",
    [O("200 metres", "200 metros"),
     O("100 metres", "100 metros"),
     O("500 metres", "500 metros"),
     O("50 metres", "50 metros")],
    1,
    "Highway Code guidance: use when you cannot see 100 m ahead.",
    "Highway Code: usar quando não ver 100 m à frente.",
)

add(
    "Child restraints: children under 12 or under 135 cm must use an appropriate child seat unless:",
    "Cadeira infantil: menores de 12 anos ou <135 cm precisam de assento adequado, exceto:",
    [O("They sit in any seat without belt", "Vão em qualquer lugar sem cinto"),
     O("EXEMPTION: sitting in rear only in a taxi; or all seats with belts already occupied by smaller children (specific rules apply)", "Exceções específicas: táxi no banco traseiro; ou todos os lugares com cinto ocupados por crianças menores (regras aplicáveis)"),
     O("They are over 8 years old only", "Só terem mais de 8 anos"),
     O("It is a short trip", "For viagem curta")],
    1,
    "Always follow current Highway Code and law for exceptions.",
    "Siga sempre o Highway Code e lei vigente.",
)

add(
    "When approaching a roundabout, you should:",
    "Ao aproximar-se de uma rotunda, deve:",
    [O("Speed up to join quickly", "Acelerar para entrar rápido"),
     O("Use Mirror–Signal–Manoeuvre and give way to traffic from the right", "Espelho–sinal–manobra e ceder ao tráfego da direita"),
     O("Always stop even if clear", "Sempre parar mesmo estando livre"),
     O("Use hazard lights to enter", "Usar quatro piscas para entrar")],
    1,
    "In the UK, give way to traffic approaching from your right.",
    "No Reino Unido, ceder ao que vem da sua direita.",
)

add(
    "If you break down on a motorway and can reach an emergency area or hard shoulder, you should:",
    "Se avariar na motorway e puder ir a área de emergência ou hard shoulder:",
    [O("Stand in a live lane to wave help", "Ficar na faixa de rodagem acenar"),
     O("Leave vehicle from passenger side if safer, stay behind barriers, call help", "Sair pelo lado do passageiro se mais seguro, atrás de barreiras, pedir ajuda"),
     O("Walk along the hard shoulder to the nearest exit", "Andar no acostamento até saída"),
     O("Stay in the driver's seat with seatbelt on in the lane", "Ficar no lugar do condutor na faixa")],
    1,
    "Safety first: avoid live lanes and moving traffic.",
    "Segurança em primeiro lugar.",
)

add(
    "Tailgating (following too closely) is dangerous because:",
    "Seguir muito perto é perigoso porque:",
    [O("It saves fuel", "Poupa combustível"),
     O("You may not stop in time if the vehicle ahead brakes suddenly", "Pode não parar a tempo se o da frente travar"),
     O("It improves aerodynamics", "Melhora aerodinâmica"),
     O("Police never notice", "Polícia não nota")],
    1,
    "Insufficient gap causes rear-end collisions.",
    "Distância insuficiente causa colisões traseiras.",
)

add(
    "Using a vehicle without insurance when required is:",
    "Usar veículo sem seguro obrigatório é:",
    [O("Allowed for learners", "Permitido a learners"),
     O("Illegal and can lead to penalties", "Ilegal e pode acarretar sanções"),
     O("OK on Sundays", "OK aos domingos"),
     O("Fine only if you crash", "Só multa se bater")],
    1,
    "Insurance requirements are strict.",
    "Requisitos de seguro são rigorosos.",
)

add(
    "A sign showing a school warning warns you to:",
    "Sinal de aviso de escola avisa para:",
    [O("Speed up before children appear", "Acelerar antes das crianças"),
     O("Expect children nearby and drive carefully", "Esperar crianças por perto e conduzir com cuidado"),
     O("Park outside gates", "Estacionar à porta"),
     O("Use horn to clear path", "Buzinar para abrir caminho")],
    1,
    "Reduce speed and stay alert near schools.",
    "Reduza velocidade e atenção perto de escolas.",
)

add(
    "Double white lines in the centre of the road (both solid) usually mean:",
    "Dupla linha branca contínua no centro costuma significar:",
    [O("Overtake freely", "Ultrapassar à vontade"),
     O("You must not cross the lines to overtake", "Não cruzar as linhas para ultrapassar"),
     O("Parking on both sides", "Estacionar dos dois lados"),
     O("Bus lane only", "Só faixa de autocarro")],
    1,
    "Solid double white: no overtaking.",
    "Dupla contínua: não ultrapassar cruzando.",
)

add(
    "You are turning left at a junction (UK: left is the nearside turn). You should position:",
    "Ao virar à esquerda num cruzamento (UK), posicione-se:",
    [O("In the right-hand lane only", "Só na faixa da direita"),
     O("Correctly in good time, using mirrors and signal", "Corretamente com antecedência, espelhos e sinal"),
     O("On the centre line", "Em cima da linha central"),
     O("In the cycle lane", "Na ciclovia")],
    1,
    "Plan the manoeuvre early.",
    "Planeje a manobra cedo.",
)

add(
    "Drink driving laws exist mainly to:",
    "Leis contra álcool ao volante existem sobretudo para:",
    [O("Reduce road safety", "Reduzir segurança"),
     O("Reduce crashes caused by impaired drivers", "Reduzir acidentes por condutores altered"),
     O("Sell more coffee", "Vender café"),
     O("Limit night driving only", "Limitar só condução noturna")],
    1,
    "Alcohol affects reaction and judgement.",
    "Álcool afeta reação e julgamento.",
)

add(
    "When MUST you wear a seat belt if fitted?",
    "Quando DEVE usar cinto, se existir?",
    [O("Only on motorways", "Só em motorway"),
     O("Whenever the vehicle is moving unless a specific exemption applies", "Sempre que o veículo se move, salvo exceções legais"),
     O("Only if police pass by", "Só se passar polícia"),
     O("Only above 30 mph", "Só acima de 30 mph")],
    1,
    "Seat belts save lives; know legal exemptions.",
    "Cintos salvam vidas; saiba exceções legais.",
)

add(
    "A yellow box junction marked on the road means:",
    "Uma caixa amarela (box junction) na via significa:",
    [O("Park briefly only", "Estacionar rapidinho"),
     O("You must not enter unless your exit is clear", "Não entrar se a saída não estiver livre"),
     O("Bus stop", "Paragem de autocarro"),
     O("National speed limit", "Limite nacional")],
    1,
    "Don't block the box.",
    "Não bloqueie a caixa.",
)

add(
    "Before overtaking, you should check:",
    "Antes de ultrapassar, deve verificar:",
     [O("Only your speedometer", "Só o velocímetro"),
     O("Mirrors and blind spots; that the road ahead is clear and legal", "Espelhos e pontos cegos; via livre e manobra legal"),
     O("Radio volume", "Volume do rádio"),
     O("Phone notifications", "Notificações do telemóvel")],
    1,
    "Overtaking needs full observation.",
    "Ultrapassagem exige observação completa.",
)

add(
    "If you feel very tired while driving, you should:",
    "Se sentir muito cansado ao volante, deve:",
    [O("Open windows and continue non-stop", "Abrir janelas e seguir sem parar"),
     O("Stop in a safe place and rest", "Parar em local seguro e descansar"),
     O("Increase speed to arrive sooner", "Acelerar para chegar antes"),
     O("Drink alcohol to relax", "Beber álcool para relaxar")],
    1,
    "Fatigue kills — take breaks.",
    "Cansaço mata — faça pausas.",
)

add(
    "A contraflow on a motorway means:",
    "Contraflow numa motorway significa:",
    [O("Traffic drives in same direction on all lanes", "Tudo no mesmo sentido"),
     O("Traffic may be directed on your side against normal flow in some lanes", "Tráfego pode ser encaminhado no sentido oposto ao normal em algumas faixas"),
     O("Only buses allowed", "Só autocarros"),
     O("Unlimited speed", "Velocidade ilimitada")],
    1,
    "Follow signs and lane markings carefully.",
    "Siga sinais e marcações com atenção.",
)

add(
    "When passing cyclists, you should leave at least about this much space at higher speeds (Highway Code guidance):",
    "Ao ultrapassar ciclistas, deixe pelo menos cerca de (orientação Highway Code, velocidades maiores):",
    [O("0.5 m", "0,5 m"),
     O("1.5 m at higher speeds as a guide", "~1,5 m em velocidades maiores (guia)"),
     O("Touching distance", "Quase a tocar"),
     O("Only if they wave", "Só se acenarem")],
    1,
    "Give cyclists plenty of room.",
    "Dê muito espaço a ciclistas.",
)

add(
    "Using a hand-held phone while supervising a learner driver:",
    "Usar telefone à mão enquanto supervisiona um learner:",
    [O("Is encouraged", "É encorajado"),
     O("Is also illegal — the supervisor must be in proper control", "Também é ilegal — supervisor deve ter controlo adequado"),
     O("OK if Bluetooth", "OK com Bluetooth"),
     O("OK on quiet roads", "OK em estradas calmas")],
    1,
    "Supervisors are subject to the same key road laws.",
    "Supervisores sujeitos às mesmas leis principais.",
)

add(
    "A slippery road surface is most likely when:",
    "Piso escorregadio é mais provável quando:",
    [O("Road has just dried after long rain", "Estrada secou após chuva longa"),
     O("There is ice, oil, wet leaves, or fresh rain after dry weather", "Gelo, óleo, folhas molhadas, ou chuva após tempo seco"),
     O("Using winter tyres in summer", "Pneus de inverno no verão"),
     O("Driving a tall vehicle", "Veículo alto")],
    1,
    "Grip can be suddenly poor — increase following distance.",
    "Aderência pode cair de repente — aumente distância.",
)

add(
    "At a junction, a person using a white cane with red bands may indicate:",
    "Num cruzamento, bengala branca com faixas vermelhas pode indicar:",
     [O("They are a tourist", "Turista"),
     O("Deafblind or combined sight/hearing impairment (take extra care)", "Surdocegueira ou deficiência combinada (muito cuidado)"),
     O("They work nearby", "Trabalham perto"),
     O("No special meaning", "Sem significado especial")],
    1,
    "Be especially considerate and observant.",
    "Seja especialmente atento e respeitoso.",
)

add(
    "Reflective studs between lanes on a motorway show:",
    "Tachas refletivas entre faixas na motorway mostram:",
    [O("Nothing at night", "Nada à noite"),
     O("Lane positions — colours help in darkness", "Posição das faixas — cores ajudam no escuro"),
     O("Speed limits only", "Só limites"),
     O("Parking zones", "Zonas de estacionamento")],
    1,
    "Red/white/amber/green studs mark edges and lanes.",
    "Tachas vermelho/branco/âmbar/verde marcam bordos e faixas.",
)

add(
    "When reversing, you should:",
    "Ao dar marcha-atrás, deve:",
    [O("Rely only on parking sensors", "Só confiar nos sensores"),
     O("Look all around and go slowly; get help if needed", "Olhar à volta e ir devagar; pedir ajuda se precisar"),
     O("Use only mirrors", "Só espelhos"),
     O("Reverse quickly to save time", "Marcha-atrás rápida para poupar tempo")],
    1,
    "All-round observation is essential.",
    "Observação 360° é essencial.",
)

add(
    "Emergency vehicles behind you with blues and twos — you should:",
    "Veículos de emergência atrás com sirene/luzes — deve:",
    [O("Suddenly stop in the lane", "Parar de repente na faixa"),
     O("Pull in safely when you can, without breaking rules or endangering others", "Encostar com segurança quando possível, sem quebrar regras nem ferir ninguém"),
     O("Accelerate to block them", "Acelerar para bloquear"),
     O("Ignore until they pass on the pavement", "Ignorar até passarem na calçada")],
    1,
    "Allow passage safely and lawfully.",
    "Facilite passagem com segurança e legalidade.",
)

add(
    "Driving without due care and attention is:",
    "Conduzir sem a devida atenção e cuidado é:",
    [O("Always legal if under the limit", "Sempre legal se 'limite' ok"),
     O("A traffic offence that can apply to careless driving", "Infração que pode aplicar-se a condução descuidada"),
     O("Only illegal at night", "Só ilegal à noite"),
     O("Encouraged in busy cities", "Encorajado em cidade cheia")],
    1,
    "Careless/inconsiderate driving laws protect all road users.",
    "Leis protegem todos os utentes da via.",
)

add(
    "A level crossing with red lights means:",
    "Passagem de nível com luzes vermelhas significa:",
    [O("Cross quickly before the train", "Atravessar antes do comboio"),
     O("Stop — a train may be approaching", "Parar — comboio pode aproximar-se"),
     O("Sound horn and go", "Buzinar e seguir"),
     O("Only advisory", "Só recomendação")],
    1,
    "Never try to beat a closing barrier.",
    "Nunca tente 'ganhar' à cancela.",
)

add(
    "When parking on a hill facing uphill with a kerb, turning wheels:",
    "Estacionar em subida com meio-fio, rodas viradas:",
    [O("Straight ahead", "Rendas"),
     O("Away from the kerb so the kerb can help stop a roll", "Para longe do meio-fio (para o meio-fio travar se o carro escorregar)"),
     O("Towards the kerb always", "Sempre para o meio-fio"),
     O("Does not matter", "Não importa")],
    1,
    "Use kerb as a last stop and handbrake, leave in gear.",
    "Use meio-fio como última barreira; travão de mão e engrenagem.",
)

add(
    "Using dipped headlights in daytime can help when:",
    "Faróis baixos de dia podem ajudar quando:",
    [O("Saving battery", "Poupar bateria"),
     O("Visibility is poor (heavy rain, spray, fog)", "Visibilidade má (chuva forte, aguaceiros, neblina)"),
     O("Driving only in tunnels", "Só em túneis"),
     O("Never — illegal in daytime", "Nunca — ilegal nos EUA")],
    1,
    "Improve your visibility to others in poor conditions.",
    "Melhore sua visibilidade para outros.",
)

add(
    "Skidding is most likely if you:",
    "Derrapagem é mais provável se:",
    [O("Brake and steer smoothly for conditions", "Travar e guiar suave para as condições"),
     O("Brake, steer or accelerate harshly on a poor grip surface", "Travar, girar volante ou acelerar bruscamente com pouca aderência"),
     O("Drive slowly always", "For sempre devagar"),
     O("Use winter tyres on snow", "Usar pneus de inverno na neve")],
    1,
    "Gentle inputs help maintain grip.",
    "Movimentos suaves ajudam a manter aderência.",
)

add(
    "A bus lane sign shows times of operation. Outside those times, cars:",
    "Faixa de autocarro com horários. Fora desses horários, carros:",
    [O("May use it if the sign allows", "Podem usar se o sinal permitir"),
     O("Must never enter", "Nunca podem entrar"),
     O("Must reverse out", "Devem dar marcha-atrás"),
     O("Must use hazard lights", "Devem usar quatro piscas")],
    0,
    "Always read the time plate on bus lanes.",
    "Leia sempre a placa de horários.",
)

add(
    "Windy weather affects high-sided vehicles because:",
    "Vento forte afeta veículos altos porque:",
    [O("They use more fuel only", "Só gastam mais"),
     O("Side winds can destabilise them", "Ventos laterais podem desestabilizar"),
     O("They are always slower legally", "São sempre mais lentos por lei"),
     O("Brakes overheat", "Travões aquecem")],
    1,
    "Allow extra space around lorries and coaches.",
    "Dê espaço extra a camiões e autocarros.",
)

add(
    "An unmarked police car may stop you — you should:",
    "Carro da polícia não marcado pode mandá-lo parar — deve:",
    [O("Speed away to a station", "Fugir a alta velocidade"),
     O("Stop in a safe well-lit place if unsure; ask for identification if worried", "Parar em local seguro e iluminado; pedir identificação se recear"),
     O("Ignore them", "Ignorar"),
     O("Only stop on motorways", "Só parar em motorway")],
    1,
    "You can drive to safety before stopping, within reason.",
    "Pode seguir até local seguro antes de parar, com razoabilidade.",
)

add(
    "The main purpose of catalytic converters is to:",
    "O principal objetivo do catalisador é:",
    [O("Increase top speed", "Aumentar velocidade máxima"),
     O("Reduce harmful exhaust emissions", "Reduzir emissões nocivas"),
     O("Cool the engine", "Arrefecer motor"),
     O("Charge the battery", "Carregar bateria")],
    1,
    "They treat exhaust gases.",
    "Tratam gases de escape.",
)

add(
    "When following a large vehicle that blocks your view ahead, you should:",
    "Seguindo um veículo grande que tapa a visão à frente, deve:",
    [O("Stay very close to see around it", "Ficar colado para ver"),
     O("Hang back until you can see clearly before overtaking", "Aumentar distância até ver bem antes de ultrapassar"),
     O("Use full beam constantly", "Máximo alto constantemente"),
     O("Overtake blind", "Ultrapassar à cega")],
    1,
    "Poor view ahead increases risk at junctions and hazards.",
    "Visão ruim aumenta risco em cruzamentos e perigos.",
)

add(
    "In a collision, an unrestrained dog in the car can:",
    "Numa colisão, um cão solto no carro pode:",
    [O("Become a projectile injuring people", "Tornar-se projétil e ferir pessoas"),
     O("Improve safety by barking", "Melhorar segurança ao latir"),
     O("Hold the steering wheel", "Segurar o volante"),
     O("Reduce insurance claims", "Reduzir sinistros")],
    0,
    "Secure pets appropriately.",
    "Segure animais de forma adequada.",
)

add(
    "A red X over a lane on a motorway gantry means:",
    "Um X vermelho sobre uma faixa num painel sobre a motorway significa:",
    [O("Lane closed to traffic — do not use it", "Faixa fechada — não usar"),
     O("Faster lane", "Faixa mais rápida"),
     O("Bus lane", "Faixa de autocarro"),
     O("Lane must be used", "Faixa obrigatória")],
    0,
    "Red X is enforced by cameras in many places.",
    "X vermelho é fiscalizado por câmaras em muitos sítios.",
)

add(
    "Before switching to main beam, you should ensure:",
    "Antes de mudar para farol alto, assegure que:",
    [O("You are always on motorways", "Está sempre em motorway"),
     O("You will not dazzle oncoming drivers or vehicles ahead", "Não vai ofuscar quem vem ou à frente"),
     O("It is daytime", "É de dia"),
     O("Speed is above 40 mph", "Velocidade > 40 mph")],
    1,
    "Dazzling causes crashes.",
    "Ofuscar causa acidentes.",
)

add(
    "If you attend a crash scene as the first help, first think:",
    "Se for o primeiro a ajudar num acidente, pense primeiro em:",
    [O("Moving all vehicles immediately", "Mover veículos já"),
     O("Danger — make the scene safe and call 999 if needed", "Perigo — tornar local seguro e ligar 999 se necessário"),
     O("Filming for social media", "Filmar para redes"),
     O("Leaving to avoid queues", "Ir-se embora para não fila")],
    1,
    "Safety, then summon emergency services.",
    "Segurança, depois emergências.",
)

# Pad to 100 with variations
topics_extra = [
    ("Ice on your windscreen before driving you must", "Gelo no pára-brisas antes de conduzir deve",
     [O("Use only wipers", "Só limpa-vidros"),
      O("Clear all glass so vision is full", "Limpar todo o vidro para visão total"),
      O("Scrape only a small patch", "Raspar só um buraquinho"),
      O("Pour boiling water", "Água a ferver")], 1,
     "Full visibility is a legal and safety requirement.",
     "Visibilidade total é requisito legal e de segurança."),
    ("Using a vehicle in a dangerous condition can be", "Usar veículo em estado perigoso pode ser",
     [O("Only a civil matter", "Só civil"),
      O("An offence — you are responsible for roadworthiness", "Infração — responsável pela aptidão à estrada"),
      O("Allowed if MOT due next month", "OK se MOT no mês seguinte"),
      O("Ignored if lights work", "Ignorado se luzes funcionam")], 1,
     "Daily checks matter.",
     "Verificações diárias importam."),
    ("Spray from Lorries reduces visibility. You should", "Aguado de camiões reduz visibilidade. Deve",
     [O("Drive closer to see through", "Chegar mais perto para ver"),
      O("Increase gap and use wipers/dipped beam as needed", "Aumentar distância e usar limpa/chuva e médios se preciso"),
      O("Use full beam always", "Longo sempre"),
      O("Overtake immediately always", "Ultrapassar sempre já")], 1,
     "Spray can hide hazards.",
     "Aguado esconde perigos."),
]

for row in topics_extra:
    add(*row)

# Numeric / scenario batch
for speed, think, brake, total in [
    (20, 6, 6, 12),
    (30, 9, 14, 23),
    (40, 12, 24, 36),
    (50, 15, 38, 53),
    (60, 18, 55, 73),
    (70, 21, 75, 96),
]:
    add(
        f"Thinking distance at about {speed} mph is often quoted near {think} m; braking distance about {brake} m — total stopping distance about {total} m (dry, typical guide). A key idea is:",
        f"Distância de reação ~{think} m e frenagem ~{brake} m a ~{speed} mph (guia típico seco) — total ~{total} m. A ideia-chave é:",
        [O("Speed barely affects distance", "Velocidade quase não afeta"),
         O("Total stopping distance grows much faster than speed", "Distância total cresce muito mais depressa que a velocidade"),
         O("Only braking distance matters", "Só a frenagem importa"),
         O("Tyres do not matter", "Pneus não importam")],
        1,
        "Approximate car lengths or meter tables show non-linear growth.",
        "Tabela em metros mostra crescimento não linear.",
    )

# Road sign meanings batch
signs = [
    ("No entry for vehicles", "Proibida entrada a veículos", "Red circle white horizontal bar", "Círculo vermelho barra branca horizontal"),
    ("Give way", "Ceder passagem", "Inverted triangle", "Triângulo invertido"),
    ("Stop", "Parar", "Octagonal STOP", "Octógono STOP"),
    ("No cycling", "Proibido ciclos", "Bicycle in red ring", "Bicicleta em anel vermelho"),
    ("National speed limit", "Limite nacional", "White circle with black diagonal stripe", "Círculo branco risca diagonal"),
    ("Pedestrian crossing ahead", "Travessia de peões à frente", "Triangular pedestrians", "Triângulo peões"),
    ("T-junction ahead", "T à frente", "Triangular T", "Triângulo T"),
    ("Bend ahead", "Curva à frente", "Triangular curve", "Triângulo curva"),
    ("Two-way traffic crosses one-way", "Dois sentidos cruza sentido único", "Triangular warning", "Triângulo aviso"),
    ("Slippery road", "Piso escorregadio", "Triangular skidding car", "Triângulo carro a derrapar"),
    ("School crossing patrol ahead", "Passage escolar à frente", "Triangular lollipop person", "Triângulo sinal escolar"),
    ("Traffic signals ahead", "Semáforos à frente", "Triangular traffic lights", "Triângulo semáforos"),
    ("Wild animals", "Animais selvagens", "Triangular deer", "Triângulo veado"),
    ("Falling rocks", "Queda de pedras", "Triangular rocks", "Triângulo pedras"),
    ("Lane reduction", "Redução de faixas", "Triangular lanes narrow", "Triângulo estreitamento"),
    ("Opening bridge", "Ponte móvel", "Triangular bridge opening", "Triângulo ponte"),
    ("Level crossing without gate", "Passagem nível sem cancelas", "Triangular train", "Triângulo comboio"),
    ("Cyclists ahead", "Ciclistas à frente", "Triangular bicycle", "Triângulo bicicleta"),
    ("Frail pedestrians", "Peões frágeis", "Triangular elderly pair", "Triângulo idosos"),
    ("Road humps", "Lombas", "Triangular hump", "Triângulo lombas"),
]

for name_en, name_pt, hint_en, hint_pt in signs:
    add(
        f"A UK theory-style question: The sign described as '{hint_en}' typically means:",
        f"Pergunta estilo theory UK: o sinal '{hint_pt}' tipicamente significa:",
        [O(name_en + " (match)", name_pt + " (corresponde)"),
         O("Parking on both sides", "Estacionar dos dois lados"),
         O("Motorway starts", "Início de motorway"),
         O("End of bus lane", "Fim de faixa de autocarro")],
        0,
        "Learn common sign shapes and colours.",
        "Aprenda formas e cores comuns.",
    )

# Fill to exactly 100
extras = [
    ("Hazard warning lights may be used when", "Quatro piscas quando",
     [O("Parking on double yellows", "Estacionar em amarelo duplo"),
      O("Your vehicle is a temporary hazard to others", "O veículo é perigo temporário para outros"),
      O("Overtaking slowly", "Ultrapassar devagar"),
      O("Every time it rains", "Sempre que chove")], 1,
     "Misuse dilutes meaning for others.",
     "Uso indevido tira o sentido ao sinal."),
    ("When joining a motorway from a slip road", "Ao entrar na motorway pela via de aceleração",
     [O("Stop at the end always", "Sempre parar no fim"),
      O("Match speed of traffic and merge safely", "Igualar velocidade e integrar com segurança"),
      O("Use hazard lights to merge", "Quatro piscas para entrar"),
      O("Enter from the hard shoulder", "Entrar pelo hard shoulder")], 1,
     "Slip roads let you build speed.",
     "Via de aceleração permite ganhar velocidade."),
    ("Middle lane hogging on a motorway can be", "Ficar na faixa do meio sem necessidade pode ser",
     [O("Safer for everyone", "Mais seguro para todos"),
      O("Inconsiderate and an offence in some circumstances", "Inconsiderado e infração em certos casos"),
      O("Required by law", "Obrigatório por lei"),
      O("Recommended in rain", "Recomendado na chuva")], 1,
     "Keep left unless overtaking when lanes allow.",
     "Mantenha-se à esquerda salvo ultrapassar quando aplicável."),
    ("Drugs (including some prescriptions) can", "Drogas (incl. receitas) podem",
     [O("Never affect driving", "Nunca afetar"),
      O("Impair driving — read labels and follow medical advice", "Alterar condução — ler rótulos e conselho médico"),
      O("Only affect young drivers", "Só jovens"),
      O("Improve reaction time", "Melhorar reação")], 1,
     "If unsure, do not drive; ask a pharmacist or doctor.",
     "Na dúvida, não conduza; pergunte a farmacêutico ou médico."),
    ("Tram tracks can catch tyres if", "Carris de elétrico podem prender pneus se",
     [O("You cross at a shallow angle in wet conditions", "Cruzar com ângulo raso em chão molhado"),
      O("You drive straight across slowly", "Cruzar em linha reta devagar"),
      O("You use indicators", "Usar piscas"),
      O("You are in a bus lane", "Estiver em faixa de autocarro")], 0,
     "Cross tram lines squarely where possible.",
     "Cruze carris o mais perpendicular possível."),
    ("A flashing red light at an airfield adjacent road may mean", "Luz vermelha intermitente junto a aeródromo pode",
     [O("Ignore — decorative", "Ignorar — decorativa"),
      O("Low flying aircraft — take extra care", "Baixa altitude de aeronaves — muito cuidado"),
      O("National speed limit", "Limite nacional"),
      O("Bus gate", "Porta de autocarro")], 1,
     "Rare but tested in some materials — stay alert.",
     "Raro mas possível em materiais — atenção."),
    ("After a front brace tyre blows, you should", "Após rebentamento de pneu dianteiro, deve",
     [O("Brake hard immediately", "Travar forte já"),
      O("Grip wheel firmly, ease off power, slow gradually", "Segurar volante, soltar aceleração, abrandar gradualmente"),
      O("Turn ignition off at speed", "Desligar ignição em movimento"),
      O("Change gear to reverse", "Meter ré")], 1,
     "Sudden braking can lose control.",
     "Travagem brusca pode perder controlo."),
    ("Using a sat-nav: positioning should", "GPS: posicionamento deve",
     [O("Block windscreen in front of you", "Tapar para-brisa à frente"),
      O("Not obstruct your view of the road", "Não obstruir visão da via"),
      O("Be held in hand while moving", "Na mão em movimento"),
      O("Replace mirrors", "Substituir espelhos")], 1,
     "Fixed safely without blocking view.",
     "Fixo sem bloquear visão."),
    ("When queuing at lights you should leave space for", "Em fila no semáforo deixe espaço para",
     [O("Motorcycles filtering only illegally", "Motas filtrar ilegalmente"),
      O("Emergency vehicles that may need to pass", "Viaturas de emergência que precisem passar"),
      O("Advertising vans", "Carrinhas de pub"),
      O("Cyclists on pavement", "Ciclistas na calçada")], 1,
     "Think access for blue-light services.",
     "Pense no acesso a emergências."),
    ("Snow chains might be needed when", "Correntes para neve quando",
     [O("Dry summer motorways", "Motorway seca no verão"),
      O("Roads are covered in snow/ice and signs advise", "Neve/gelo e sinais aconselham"),
      O("City centre 20 mph", "Zona 20 mph"),
      O("Never in UK", "Nunca no UK")], 1,
     "Rare in England but concept appears in theory topics.",
     "Raro na Inglaterra mas conceito aparece nos temas."),
]

for row in extras:
    add(*row)

# Trim or pad to 100
while len(Q) < 100:
    i = len(Q)
    add(
        f"Practice question {i+1}: Keeping a safe space in traffic mainly reduces",
        f"Pergunta prática {i+1}: Manter espaço seguro sobretudo reduz",
        [O("Fuel use only", "Só combustível"),
         O("Risk of collisions when something stops suddenly", "Risco de choque se algo parar de repente"),
         O("Need for indicators", "Necessidade de piscas"),
         O("Insurance premiums always", "Prémios sempre")],
        1,
        "Space gives time to react.",
        "Espaço dá tempo para reagir.",
    )

Q = Q[:100]

js = "/* Gerado por build_questions.py — conteúdo de prática, não oficial DVSA */\nwindow.QUESTIONS = " + json.dumps(Q, ensure_ascii=False, indent=2) + ";\n"

with open("public/questions.js", "w", encoding="utf-8") as f:
    f.write(js)

print("Wrote", len(Q), "questions to public/questions.js")
