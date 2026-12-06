# Teoria della minimizzazione del rischio medio

## Dall'asimmetria decisionale individuale all'evoluzione delle strutture sociali

**Autore:** Davide Carboni  
**Versione:** 0.2 – Dicembre 2026  
**Denominazione internazionale:** Mean Risk Minimization Theory (MRMT)  
**Stato:** Manuscript preliminare – Working paper

## Abstract

La Teoria della minimizzazione del rischio medio (TMRM) propone un modello interpretativo delle dinamiche evolutive delle comunità umane fondato sull'esistenza di un'asimmetria nella valutazione individuale del rischio e delle opportunità.

L'ipotesi fondamentale è che gli individui, posti di fronte alla possibilità di modificare il proprio stato, richiedano mediamente che il valore atteso dell'opportunità superi quello del rischio di una quantità positiva, denominata *margine di prudenza*. Tale margine non è necessariamente costante, ma può dipendere dal patrimonio materiale e immateriale acquisito, dall'età, dalle responsabilità individuali e dall'orizzonte temporale percepito.

La teoria ipotizza che l'aggregazione di queste preferenze individuali costituisca una forza capace di orientare l'evoluzione delle comunità, manifestandosi progressivamente nelle infrastrutture, nelle istituzioni, nelle norme sociali e nelle organizzazioni.

Viene introdotta una distinzione tra prudenza individuale, prudenza collettiva, prudenza accumulata e rischio effettivo. Si propone inoltre una metodologia sperimentale per misurare la soglia individuale di accettazione del cambiamento e le sue manifestazioni sociali.

Infine, la teoria considera la possibilità che un eccesso di prudenza produca effetti controintuitivi, aumentando il rischio derivante dall'inazione e riducendo la capacità adattiva della comunità.

La TMRM si presenta come un programma di ricerca interdisciplinare, suscettibile di formalizzazione matematica, simulazione computazionale e validazione empirica.

**Parole chiave:** rischio, prudenza, opportunità, teoria dei giochi, comportamento collettivo, demografia, sistemi complessi, evoluzione sociale, rischio dell'inazione.

---

## 1. Introduzione

Le comunità umane sono sistemi complessi costituiti da individui che prendono continuamente decisioni in condizioni di incertezza.

Tali decisioni riguardano la salute, il lavoro, la mobilità, gli investimenti, l'educazione, l'adozione delle tecnologie e, più in generale, la possibilità di modificare la propria condizione attraverso l'assunzione di nuovi rischi.

Ogni decisione implica un confronto, esplicito o implicito, tra le conseguenze negative che potrebbero derivarne e le opportunità che essa potrebbe generare.

La teoria economica classica ha frequentemente interpretato questo processo attraverso modelli di massimizzazione dell'utilità attesa. L'economia comportamentale ha successivamente evidenziato come gli individui manifestino deviazioni sistematiche rispetto ai modelli decisionali puramente razionali, tra cui l'avversione alle perdite, la preferenza per lo stato corrente e una valutazione non lineare delle probabilità.

La Teoria della minimizzazione del rischio medio nasce dall'ipotesi che queste caratteristiche individuali non producano soltanto effetti circoscritti alle singole decisioni, ma costituiscano una forza capace di orientare l'evoluzione delle strutture sociali.

La questione centrale non è quindi stabilire semplicemente se gli individui siano prudenti, ma comprendere quali conseguenze produca la presenza diffusa della prudenza all'interno di una comunità.

Una strada dotata di barriere protettive, una scuola caratterizzata da procedure di sicurezza, un'impresa che richiede molteplici autorizzazioni prima di effettuare un investimento o una società che adotta lentamente nuove tecnologie potrebbero rappresentare manifestazioni differenti di una medesima dinamica sottostante.

La prudenza individuale potrebbe sedimentarsi nel tempo, trasformandosi in una proprietà dell'ambiente materiale e istituzionale nel quale operano le generazioni successive.

---

## 2. Il problema decisionale elementare

Si consideri un individuo posto di fronte alla possibilità di intraprendere un'azione, denominata nel seguito *impresa*, indipendentemente dalla sua natura economica, professionale o personale.

Nella formulazione elementare si assumono due possibili esiti, mutuamente esclusivi ed esaustivi:

- un esito negativo, caratterizzato da una probabilità P e da un danno D;
- un esito positivo, caratterizzato da una probabilità 1 − P e da un guadagno G.

Si definiscono pertanto:

**R = P × D**

**O = (1 − P) × G**

Dove R rappresenta il rischio inteso come perdita attesa, mentre O rappresenta l'opportunità intesa come guadagno atteso.

Assumendo che i guadagni e le perdite siano espressi mediante una metrica comune, il valore atteso netto dell'impresa è:

**V = O − R**

Un agente neutrale rispetto al rischio, in assenza di altri costi e vincoli, dovrebbe intraprendere l'impresa quando:

**O > R**

La TMRM introduce una diversa condizione decisionale, caratterizzata dalla presenza di un margine aggiuntivo.

---

## 3. Il principio di asimmetria decisionale

### 3.1 Postulato fondamentale

Il primo postulato della teoria è che gli individui tendano mediamente a richiedere un surplus di opportunità rispetto al rischio assunto prima di modificare il proprio stato.

La condizione decisionale individuale diventa:

**O > R + r**

Dove r rappresenta il *margine di prudenza individuale*.

In presenza di un margine positivo, l'individuo può rinunciare a un'impresa anche quando questa presenta un valore atteso netto favorevole.

La regione decisionale:

**R < O ≤ R + r**

viene denominata *regione di prudenza*.

All'interno di tale regione, l'opportunità non è sufficiente a determinare l'azione, nonostante il suo valore atteso sia superiore al rischio.

### 3.2 Interpretazione del margine di prudenza

Il parametro r non rappresenta una componente aggiuntiva del rischio oggettivo.

Esso rappresenta una soglia comportamentale: la quantità minima di beneficio atteso aggiuntivo che l'individuo richiede per accettare l'incertezza associata al cambiamento.

Un valore positivo di r indica una preferenza per la conservazione dello stato corrente, relativamente a una decisione caratterizzata da rischio.

Un valore nullo indica neutralità rispetto al valore atteso.

Un valore negativo indica la disponibilità ad assumere un'impresa anche in presenza di un valore atteso netto negativo.

L'ammissione di valori negativi è necessaria affinché l'ipotesi di una prudenza mediamente positiva rimanga empiricamente verificabile.

### 3.3 Esempio

Si consideri un'impresa caratterizzata da:

- probabilità di fallimento del 50%;
- danno potenziale di 1.000 unità;
- guadagno potenziale di 1.400 unità.

Il rischio atteso è pari a 500 e l'opportunità attesa è pari a 700.

L'impresa presenta quindi un valore atteso positivo di 200.

Un individuo caratterizzato da un margine di prudenza inferiore a 200 accetterebbe l'impresa. Un individuo caratterizzato da un margine superiore o uguale a 200 la rifiuterebbe.

La medesima situazione oggettiva può pertanto produrre decisioni differenti.

---

## 4. Generalizzazione del modello decisionale

La formulazione elementare assume implicitamente che la conservazione dello stato corrente non comporti rischi o opportunità incrementali.

Nella realtà, anche la mancata azione può produrre conseguenze negative o favorevoli.

Si considerino due alternative:

- A: intraprendere un cambiamento;
- B: conservare lo stato corrente.

Ciascuna alternativa è caratterizzata da un proprio rischio e da una propria opportunità.

La condizione decisionale generalizzata diventa:

**Oₐ − Rₐ > Oᵦ − Rᵦ + r**

Il cambiamento viene intrapreso quando il vantaggio atteso rispetto alla conservazione dello stato corrente supera il margine di prudenza individuale.

Questa formulazione consente di distinguere l'avversione al rischio dalla preferenza per lo stato corrente, pur riconoscendo che entrambe possono contribuire alla soglia osservata.

Consente inoltre di rappresentare situazioni nelle quali la mancata azione costituisce una scelta più rischiosa dell'azione stessa.

Un'impresa che rifiuta l'adozione di una nuova tecnologia, per esempio, potrebbe evitare i rischi immediati associati alla sua introduzione, esponendosi tuttavia a rischi futuri di obsolescenza e perdita di competitività.

Nelle formulazioni successive, il modello potrà essere esteso a decisioni caratterizzate da molteplici esiti, probabilità incerte e conseguenze distribuite nel tempo.

---

## 5. Rischio oggettivo e percezione soggettiva

Gli individui non necessariamente percepiscono il rischio e l'opportunità in maniera corrispondente ai rispettivi valori attesi oggettivi.

È possibile introdurre due coefficienti soggettivi:

**Rₛ = αR**

**Oₛ = βO**

Dove:

- α rappresenta il coefficiente di valorizzazione soggettiva del rischio;
- β rappresenta il coefficiente di valorizzazione soggettiva dell'opportunità.

La condizione decisionale diventa:

**βO > αR + r**

La rinuncia a un'impresa può quindi derivare da almeno tre fenomeni distinti:

1. Una maggiore percezione del rischio.
2. Una minore valorizzazione dell'opportunità.
3. Una preferenza aggiuntiva per la conservazione dello stato corrente.

Questi fenomeni possono produrre decisioni apparentemente equivalenti pur derivando da meccanismi psicologici differenti.

La soglia osservata sperimentalmente rappresenta inizialmente una misura composita di tali fenomeni. La loro identificazione separata richiede protocolli sperimentali specifici.

---

## 6. Il principio della prudenza endogena

### 6.1 Il ciclo di vita individuale

La teoria ipotizza che la prudenza non costituisca una proprietà immutabile dell'individuo, ma dipenda dalla sua condizione esistenziale.

Si individuano almeno tre variabili esplicative fondamentali:

- A: età anagrafica;
- W: patrimonio materiale e immateriale acquisito;
- T: orizzonte temporale futuro percepito.

Il patrimonio comprende non soltanto la ricchezza economica, ma anche la posizione professionale, la reputazione, le relazioni, la stabilità familiare e le condizioni sociali raggiunte.

L'orizzonte temporale rappresenta il periodo entro il quale l'individuo ritiene di poter beneficiare delle conseguenze positive delle proprie decisioni o recuperare dalle conseguenze negative.

Si propone pertanto:

**rᵢ = f(Aᵢ, Wᵢ, Tᵢ, Xᵢ)**

Dove X comprende ulteriori caratteristiche individuali e contestuali.

### 6.2 Giovinezza e accumulazione

Un individuo giovane, caratterizzato da un patrimonio limitato e da un lungo orizzonte temporale, potrebbe attribuire un valore elevato alle opportunità.

La disponibilità di tempo può aumentare la possibilità percepita di recuperare eventuali perdite, ripetere un'impresa fallita o beneficiare di un investimento nel lungo periodo.

La limitata presenza di posizioni acquisite può inoltre ridurre il valore attribuito alla conservazione dello stato corrente.

### 6.3 Maturità e conservazione

Un individuo adulto che abbia raggiunto una posizione economica, familiare o professionale consolidata potrebbe sviluppare una maggiore preferenza per la conservazione.

L'azione non viene più valutata esclusivamente in funzione di ciò che potrebbe generare, ma anche in funzione di quanto potrebbe compromettere.

L'accumulazione patrimoniale può quindi modificare la funzione decisionale individuale.

Tale relazione non è necessariamente univoca: un patrimonio maggiore potrebbe anche aumentare la capacità di assorbire le perdite e favorire l'assunzione di rischi.

### 6.4 Vecchiaia e contrazione delle opportunità

Un individuo caratterizzato da un orizzonte temporale percepito più breve potrebbe attribuire un valore inferiore alle opportunità i cui benefici si manifestano nel futuro.

In questo caso, la riduzione della propensione all'azione non deriverebbe necessariamente da una maggiore percezione del rischio, ma da una contrazione del valore soggettivo dell'opportunità.

La maturità e la vecchiaia potrebbero quindi produrre comportamenti simili attraverso meccanismi differenti.

### 6.5 Formulazione del postulato

Il margine di prudenza individuale dipende, almeno in parte, dalla condizione raggiunta dall'individuo e dalle prospettive future che egli ritiene accessibili.

Poiché le decisioni individuali contribuiscono a modificare tali condizioni, la prudenza può essere interpretata come una variabile endogena della dinamica evolutiva.

Le relazioni specifiche tra età, patrimonio, orizzonte temporale e prudenza costituiscono ipotesi empiriche, non assunzioni universali.

---

## 7. Dall'individuo alla comunità

### 7.1 Prudenza media

Si consideri una comunità composta da N individui, ciascuno caratterizzato da un margine di prudenza rᵢ.

La prudenza media della comunità è definita come:

**r̄ = (1/N) Σᵢ rᵢ**

La prima ipotesi statistica della TMRM è che, in condizioni sperimentali definite:

**E[rᵢ] > 0**

Non è necessario che tutti gli individui manifestino un margine positivo. È sufficiente ipotizzare che l'effetto aggregato della distribuzione delle preferenze produca una soglia media positiva.

### 7.2 Normalizzazione

Il margine assoluto di prudenza presenta un limite: dipende dall'unità di misura e dall'entità della decisione.

Per confrontare individui esposti a rischi di diversa dimensione si introduce, per R > 0, un coefficiente relativo di prudenza:

**ρᵢ = rᵢ / R**

La condizione decisionale diventa:

**O > R(1 + ρᵢ)**

Un coefficiente pari a 0,5 indica che l'individuo richiede un'opportunità superiore del 50% al rischio atteso.

Il coefficiente è adimensionale, ma non necessariamente indipendente dal contesto, dall'entità assoluta del danno o dalle risorse dell'individuo.

### 7.3 Community Prudence Index

Si propone un indice denominato *Community Prudence Index* (CPI):

**CPI = (1/N) Σᵢ ρᵢ**

L'indice rappresenta il surplus relativo medio di opportunità richiesto dagli individui di una comunità per accettare un'impresa, relativamente a un insieme standardizzato di scenari decisionali.

Per campioni non uniformi, il CPI dovrà essere calcolato utilizzando opportuni pesi statistici.

Il CPI non rappresenta una misura della sicurezza della comunità, né del suo rischio effettivo. Rappresenta una misura delle sue preferenze decisionali aggregate.

### 7.4 Distribuzione della prudenza

La media non costituisce una descrizione sufficiente della comunità.

Due popolazioni possono presentare il medesimo CPI pur essendo caratterizzate da distribuzioni profondamente differenti.

Si introduce quindi la funzione di distribuzione cumulativa:

**Fρ(x) = Pr(ρᵢ ≤ x)**

In presenza di uno scenario comune, la quota teorica di individui disposti ad accettare un'impresa è:

**Pr(azione) = Pr(ρᵢ < O/R − 1)**

La distribuzione della prudenza consente pertanto di costruire una curva di accettazione del cambiamento.

Tale curva descrive la percentuale della popolazione che sarebbe disposta ad agire in funzione del surplus relativo di opportunità disponibile.

---

## 8. Misurazione sperimentale della prudenza

### 8.1 Prudence Threshold Test

La TMRM propone lo sviluppo di uno strumento sperimentale denominato *Prudence Threshold Test* (PTT).

Lo strumento è finalizzato a stimare la soglia alla quale un individuo modifica la propria decisione di fronte a un insieme progressivo di opportunità.

A ciascun partecipante vengono presentati scenari caratterizzati da probabilità, danni e guadagni definiti.

Il rischio viene mantenuto costante, mentre il valore dell'opportunità viene progressivamente modificato.

| Rischio atteso | Opportunità attesa | Surplus | Decisione osservata |
|---:|---:|---:|---|
| 500 | 400 | −100 | No |
| 500 | 500 | 0 | No |
| 500 | 600 | 100 | No |
| 500 | 700 | 200 | No |
| 500 | 800 | 300 | Sì |
| 500 | 900 | 400 | Sì |

Nell'esempio, il margine di prudenza individuale è compreso tra 200 incluso e 300 escluso.

Il coefficiente relativo di prudenza è quindi compreso tra 0,4 e 0,6.

La stima può essere raffinata attraverso ulteriori decisioni presentate al partecipante.

### 8.2 Dimensioni sperimentali

Gli scenari dovrebbero variare sistematicamente rispetto a:

- probabilità dell'esito negativo;
- entità del danno;
- entità del guadagno;
- reversibilità della decisione;
- tempo necessario per conseguire il beneficio;
- possibilità di recuperare le perdite;
- disponibilità economica del partecipante;
- conseguenze per soggetti terzi;
- rischio associato alla mancata azione.

La sperimentazione dovrebbe comprendere sia scenari ipotetici sia decisioni associate a incentivi reali.

### 8.3 Prudenza multidimensionale

Non è necessariamente corretto assumere che un individuo manifesti il medesimo coefficiente di prudenza in tutti gli ambiti della propria esistenza.

Un individuo potrebbe essere estremamente prudente nelle decisioni sanitarie e contemporaneamente propenso al rischio nelle decisioni finanziarie.

Si introduce pertanto un vettore individuale:

**ρᵢ = (ρᵢ₁, ρᵢ₂, …, ρᵢₖ)**

Le componenti possono rappresentare differenti ambiti decisionali, quali salute, economia, mobilità, tecnologia e relazioni sociali.

L'esistenza di una componente generale della prudenza, comune ai differenti ambiti, costituisce essa stessa un'ipotesi da verificare.

### 8.4 Validazione dello strumento

Il PTT dovrà essere sottoposto a verifiche riguardanti:

- validità di costrutto;
- affidabilità delle misurazioni;
- riproducibilità;
- validità predittiva;
- sensibilità alle variazioni temporali;
- invarianza rispetto alle caratteristiche culturali e demografiche;
- capacità di distinguere prudenza, incomprensione, vincoli economici e percezione soggettiva del rischio.

L'obiettivo iniziale non è dimostrare la teoria, ma costruire uno strumento che permetta di sottoporla a verifica.

---

## 9. La dimensione demografica della prudenza

La composizione demografica di una comunità potrebbe influenzare la distribuzione aggregata delle preferenze decisionali.

Se il margine individuale di prudenza dipende dall'età, dal patrimonio e dall'orizzonte temporale, allora il CPI di una società dipenderà anche dalla distribuzione di tali caratteristiche nella popolazione.

Si consideri una funzione di prudenza individuale ρ(A,W,T).

La prudenza aggregata di una popolazione può essere rappresentata come il valore atteso di tale funzione rispetto alla distribuzione congiunta delle caratteristiche demografiche e patrimoniali.

La teoria formula quindi una serie di possibili predizioni.

Una popolazione prevalentemente giovane potrebbe manifestare una maggiore disponibilità alla sperimentazione e all'accumulazione.

Una popolazione caratterizzata da un patrimonio consolidato potrebbe manifestare una maggiore preferenza per la conservazione delle posizioni acquisite.

Una popolazione con un orizzonte temporale mediamente più breve potrebbe attribuire un valore inferiore alle opportunità i cui benefici si manifestano nel lungo periodo.

### 9.1 Il confronto tra Italia e India

Italia e India costituiscono un possibile caso di studio, essendo caratterizzate da strutture demografiche significativamente differenti.

La TMRM ipotizza che, isolando gli effetti delle condizioni economiche, culturali e istituzionali, una diversa composizione demografica possa produrre differenti distribuzioni della soglia di accettazione del cambiamento.

Un confronto empirico dovrebbe prevedere:

- campioni rappresentativi delle popolazioni adulte;
- scenari decisionali comparabili;
- normalizzazione rispetto al potere d'acquisto;
- rilevazione delle condizioni patrimoniali;
- distinzione tra effetti anagrafici e generazionali;
- controllo delle differenze istituzionali e culturali.

La teoria non assume che una popolazione giovane sia necessariamente meno prudente di una popolazione anziana. Tale relazione rappresenta una predizione condizionata da sottoporre a verifica.

---

## 10. Il problema dell'aggregazione sociale

L'esistenza di una soglia media positiva di prudenza non implica automaticamente che la società adotti decisioni corrispondenti a tale soglia.

Gli individui non esercitano tutti la medesima influenza sulle decisioni collettive.

In una scuola, le decisioni possono dipendere dalla direzione, dagli insegnanti, dalle famiglie e dalle autorità pubbliche.

In un'impresa, possono dipendere dagli amministratori, dagli azionisti, dai dirigenti e dai finanziatori.

Nella progettazione delle infrastrutture, possono dipendere dagli organismi tecnici, dalle amministrazioni, dai legislatori e dagli enti regolatori.

La trasformazione della prudenza individuale in prudenza sociale è quindi mediata dalle strutture decisionali.

Per ciascun ambito j si può ipotizzare una soglia di prudenza effettiva:

**Πⱼ = Σᵢ wᵢⱼρᵢ**

Dove wᵢⱼ rappresenta il peso decisionale dell'individuo i nell'ambito j, con pesi non negativi e somma unitaria.

Una comunità potrebbe pertanto presentare una prudenza istituzionale superiore o inferiore a quella rilevata nella popolazione generale.

Questa distinzione è necessaria per evitare di attribuire direttamente alle preferenze individuali fenomeni che dipendono dalla distribuzione del potere decisionale.

---

## 11. Le manifestazioni sociali della prudenza

### 11.1 Dal comportamento individuale alle strutture sociali

Il secondo nucleo fondamentale della TMRM riguarda la trasformazione della prudenza individuale in strutture osservabili.

La teoria ipotizza che una parte della prudenza esercitata dagli individui venga incorporata progressivamente nell'organizzazione della comunità.

Si distinguono due forme di sedimentazione.

**Sedimentazione materiale:** la prudenza viene incorporata in infrastrutture, edifici, dispositivi e sistemi tecnologici.

**Sedimentazione immateriale:** la prudenza viene incorporata in norme, regolamenti, procedure, convenzioni sociali, sistemi assicurativi e strutture organizzative.

Una barriera stradale, un requisito antisismico, una procedura di autorizzazione o una limitazione delle attività scolastiche possono costituire manifestazioni di precedenti decisioni orientate alla riduzione del rischio.

La teoria non assume che ogni struttura protettiva derivi dalla prudenza individuale. Le infrastrutture e le istituzioni possono essere determinate da molteplici fattori.

### 11.2 Scuola ed educazione

La prudenza può manifestarsi nel sistema educativo attraverso la regolamentazione delle attività, la sorveglianza degli studenti, la limitazione delle esperienze considerate pericolose e l'introduzione di procedure autorizzative.

Possibili indicatori comprendono:

- frequenza delle attività extrascolastiche;
- limitazioni delle attività per motivi di sicurezza;
- procedure necessarie per organizzare escursioni;
- tempo dedicato alla gestione documentale dei rischi;
- frequenza degli infortuni per unità di esposizione.

L'ipotesi è che tali manifestazioni riflettano, almeno in parte, le preferenze di prudenza dei soggetti responsabili delle decisioni.

### 11.3 Mobilità e infrastrutture stradali

La prudenza può manifestarsi attraverso:

- limiti di velocità;
- barriere protettive;
- attraversamenti pedonali;
- separazione dei flussi di traffico;
- controlli preventivi;
- investimenti in sistemi di sicurezza;
- limitazioni alla circolazione.

Gli indicatori dovrebbero distinguere la quantità di misure adottate dalla loro efficacia effettiva.

Una strada caratterizzata da un elevato numero di misure protettive non è necessariamente più sicura di una strada che ne presenta un numero inferiore.

### 11.4 Imprese e imprenditorialità

In ambito economico, la prudenza può manifestarsi attraverso la preferenza per investimenti incrementali, il ricorso alle assicurazioni, la limitazione dell'indebitamento e l'introduzione di procedure decisionali preventive.

Possibili indicatori comprendono:

- tasso di creazione di nuove imprese;
- rinuncia all'attività imprenditoriale per timore del fallimento;
- investimenti in ricerca ad alta incertezza;
- propensione all'indebitamento;
- investimenti in sicurezza e gestione del rischio;
- numero di livelli autorizzativi;
- tempo necessario per approvare nuovi investimenti.

### 11.5 Pubblica amministrazione

Nelle amministrazioni pubbliche, la prudenza può manifestarsi attraverso controlli preventivi, procedure documentali, molteplicità dei livelli decisionali e requisiti autorizzativi.

La teoria ipotizza che alcune forme di complessità procedurale possano derivare dalla sedimentazione progressiva di misure introdotte per evitare conseguenze negative.

La complessità amministrativa può tuttavia dipendere anche da esigenze di trasparenza, coordinamento, legalità, equità e controllo del potere.

### 11.6 Tecnologia e innovazione

La prudenza può influenzare la velocità di adozione delle nuove tecnologie.

Tra le possibili manifestazioni figurano la richiesta di certificazioni, la sperimentazione preliminare, l'adozione graduale e la preferenza per soluzioni consolidate.

La prudenza può ridurre i rischi associati all'introduzione di tecnologie immature, ma anche ritardare la disponibilità di strumenti capaci di ridurre rischi preesistenti.

### 11.7 Sanità e ambiente costruito

Nel settore sanitario, la prudenza può manifestarsi attraverso programmi di prevenzione, screening, protocolli clinici e pratiche di medicina difensiva.

Nell'edilizia può manifestarsi attraverso requisiti strutturali, margini di sicurezza, protezioni antincendio e misure di mitigazione del rischio ambientale.

Anche in questi ambiti è necessario distinguere la preferenza per la sicurezza dalla disponibilità economica e tecnologica necessaria per implementarla.

---

## 12. Social Prudence Signature

Per rappresentare le manifestazioni osservabili della prudenza si propone uno strumento denominato *Social Prudence Signature* (SPS), o firma sociale della prudenza.

La SPS è costituita da un vettore di indicatori settoriali:

**SPS = (M₁, M₂, …, Mₖ)**

Ciascuna componente rappresenta una misura, o un insieme di misure, delle manifestazioni della prudenza in un determinato ambito sociale.

| Ambito | Possibile indicatore di prudenza manifestata | Indicatore di esito |
|---|---|---|
| Scuola | Limitazioni preventive delle attività | Infortuni per ora di attività |
| Strade | Investimenti in protezione per chilometro | Mortalità per distanza percorsa |
| Imprese | Spesa per gestione del rischio | Perdite operative |
| Imprenditorialità | Rinuncia all'impresa per timore del fallimento | Creazione, crescita e fallimento delle imprese |
| Tecnologia | Tempo necessario per l'adozione | Incidenti e perdite da obsolescenza |
| Sanità | Intensità delle misure preventive | Mortalità e morbilità evitabili |
| Amministrazione | Controlli preventivi per procedimento | Danni, errori e ritardi |
| Edilizia | Misure di protezione strutturale | Danni a parità di evento |

La SPS non dovrebbe essere inizialmente ridotta a un unico indice sintetico.

La rappresentazione multidimensionale consente di verificare se le manifestazioni della prudenza siano correlate tra i differenti ambiti oppure costituiscano fenomeni sostanzialmente indipendenti.

La validazione della SPS richiederà inoltre di verificare che gli indicatori selezionati non rappresentino semplicemente il livello di ricchezza, sviluppo tecnologico o capacità amministrativa della comunità.

---

## 13. La prudenza accumulata

### 13.1 Prudenza come variabile di stato

La prudenza manifestata nelle strutture sociali potrebbe non dipendere esclusivamente dalle preferenze della popolazione attuale.

Una comunità eredita infrastrutture, istituzioni e norme prodotte dalle generazioni precedenti.

Si distingue quindi tra:

- **prudenza corrente**, rappresentata dalle preferenze decisionali degli individui contemporanei;
- **prudenza accumulata**, rappresentata dalle strutture protettive sedimentate nel corso del tempo.

Una società potrebbe presentare un patrimonio elevato di misure protettive pur essendo composta da una popolazione attualmente meno prudente.

### 13.2 Modello dinamico

In una prima formulazione, la dinamica della prudenza accumulata nel settore j può essere rappresentata come:

**dMⱼ/dt = Iⱼ(t) − δⱼMⱼ(t)**

Dove:

- Mⱼ rappresenta lo stock di strutture protettive;
- Iⱼ rappresenta il flusso di nuove misure introdotte;
- δⱼ rappresenta il tasso di obsolescenza, rimozione o perdita di efficacia delle misure esistenti.

Il flusso Iⱼ può dipendere dalla prudenza effettiva dei decisori, dalle risorse disponibili, dalle condizioni tecnologiche, dalle norme e dall'esposizione al rischio.

Una possibile estensione è:

**Iⱼ(t) = gⱼ(Πⱼ, W, Rⱼ, Zⱼ)**

La prudenza può quindi essere interpretata come una forza che contribuisce a modificare l'ambiente sociale nel tempo.

### 13.3 Memoria sociale

Le strutture protettive possono costituire una forma di memoria collettiva.

Una generazione può beneficiare di misure introdotte in risposta a eventi negativi che non ha direttamente sperimentato.

Le istituzioni e le infrastrutture possono pertanto conservare gli effetti delle precedenti decisioni di prudenza anche quando viene meno la percezione originaria del rischio.

---

## 14. Elasticità sociale della prudenza

Per misurare la relazione tra la prudenza aggregata e le sue manifestazioni osservabili, si introduce il concetto di *elasticità sociale della prudenza*.

Per un indicatore sociale Xⱼ, quando le grandezze considerate sono positive, si definisce:

**εⱼ = ∂ln(Xⱼ) / ∂ln(CPI)**

L'elasticità rappresenta la sensibilità relativa di un indicatore sociale rispetto a una variazione della prudenza aggregata, mantenendo costanti le altre variabili rilevanti.

Per esempio, un'elasticità negativa del tasso di creazione delle imprese suggerirebbe che un aumento della prudenza collettiva è associato a una riduzione dell'attività imprenditoriale.

Un'elasticità positiva degli investimenti in sicurezza suggerirebbe invece che la prudenza favorisce l'introduzione di misure protettive.

In presenza di valori nulli o negativi del CPI sarà necessario utilizzare misure alternative, come la derivata assoluta o la semi-elasticità.

La stima di tali relazioni non implica automaticamente un rapporto causale.

L'identificazione della causalità richiederà il controllo dei fattori confondenti e l'analisi della direzione temporale delle relazioni.

---

## 15. Il principio di minimizzazione emergente del rischio medio

### 15.1 Definizione del rischio medio

Si consideri una comunità composta da N individui.

Ciascun individuo è caratterizzato da un'esposizione effettiva al rischio Rᵢ(t), definita rispetto a uno specifico dominio, orizzonte temporale e insieme di possibili conseguenze.

Il rischio medio della comunità è:

**R̄(t) = (1/N) Σᵢ Rᵢ(t)**

Il rischio medio effettivo deve essere mantenuto distinto dal margine medio di prudenza.

Il primo rappresenta una proprietà dell'esposizione della comunità alle conseguenze negative di eventi incerti.

Il secondo rappresenta una proprietà delle preferenze decisionali dei suoi membri.

### 15.2 Congettura macroscopica

La TMRM ipotizza che, sotto determinate condizioni, la presenza diffusa di un margine positivo di prudenza contribuisca alla riduzione del rischio medio della comunità.

La formulazione iniziale della congettura è:

**E[R̄(t + Δt) − R̄(t) | S(t) ∈ C] ≤ 0**

Dove S(t) rappresenta lo stato della comunità e C l'insieme delle condizioni di applicabilità della teoria.

Il passaggio dalla prudenza individuale alla riduzione del rischio collettivo non costituisce una conseguenza matematica immediata.

Esso rappresenta il principale problema scientifico della TMRM.

### 15.3 Condizioni di applicabilità

La dinamica di minimizzazione potrebbe essere favorita da:

- disponibilità di informazioni attendibili;
- osservabilità delle conseguenze delle decisioni;
- interazioni ripetute;
- apprendimento individuale e collettivo;
- conservazione della conoscenza;
- disponibilità di risorse per introdurre misure protettive;
- limitata possibilità di trasferire il rischio verso terzi;
- adeguata considerazione delle conseguenze della mancata azione.

Queste condizioni dovranno essere definite operativamente e misurate indipendentemente dal risultato osservato.

---

## 16. Esternalità e trasferimento del rischio

La minimizzazione del rischio individuale non coincide necessariamente con quella del rischio collettivo.

Un individuo può ridurre la propria esposizione trasferendo il rischio verso altri soggetti.

Un'impresa può ridurre il proprio rischio economico trasferendolo ai fornitori.

Un'organizzazione può ridurre la responsabilità dei propri decisori introducendo procedure che producono costi e ritardi per gli utenti.

Un risparmiatore può ridurre il rischio individuale ritirando i propri depositi da un'istituzione finanziaria, contribuendo tuttavia a incrementarne il rischio di collasso.

La prudenza individuale può quindi produrre almeno quattro differenti risultati:

| Effetto | Rischio individuale | Rischio collettivo |
|---|---|---|
| Riduzione cooperativa | Diminuisce | Diminuisce |
| Trasferimento | Diminuisce | Invariato |
| Esternalizzazione dannosa | Diminuisce | Aumenta |
| Assunzione protettiva | Aumenta | Diminuisce |

La teoria deve individuare le condizioni nelle quali prevalgono le dinamiche di riduzione effettiva rispetto a quelle di trasferimento.

---

## 17. Rischio dell'azione e rischio dell'inazione

### 17.1 Due categorie complementari

Una distinzione fondamentale riguarda il rischio derivante dall'intraprendere un'impresa e quello derivante dalla mancata azione.

Si definiscono:

- Rₐ: rischio associato all'azione;
- Rₙ: rischio associato all'inazione.

Un aumento della prudenza potrebbe ridurre l'esposizione ad alcune categorie di rischio dell'azione, aumentando tuttavia l'esposizione ai rischi derivanti dalla conservazione dello stato corrente.

Il rifiuto di un trattamento medico può evitare gli effetti collaterali del trattamento, ma aumentare il rischio di aggravamento della patologia.

Il rifiuto di un investimento può evitare una perdita finanziaria immediata, ma compromettere la competitività futura.

La limitazione delle esperienze formative può ridurre alcuni rischi immediati, ma potrebbe produrre conseguenze sfavorevoli sulle capacità future degli individui.

### 17.2 Il costo della prudenza

Oltre al rischio effettivo, occorre considerare:

- Cₚ: costo delle misure protettive;
- Oₚ: opportunità perdute in conseguenza delle decisioni di prudenza.

Il costo della prudenza può essere economico, temporale, organizzativo o sociale.

La valutazione complessiva deve evitare di contabilizzare più volte le medesime conseguenze sotto categorie differenti.

Una riduzione del rischio non è necessariamente desiderabile quando il costo sostenuto o le opportunità sacrificate risultano sproporzionati.

### 17.3 Prudenza ottimale

La TMRM introduce l'ipotesi che la relazione tra prudenza aggregata e rischio complessivo possa essere non monotona.

Per livelli relativamente bassi di prudenza, un suo incremento potrebbe ridurre l'esposizione a comportamenti pericolosi.

Per livelli relativamente elevati, un ulteriore incremento potrebbe ridurre la capacità adattiva della comunità e aumentare il rischio dell'inazione.

Potrebbe quindi esistere, in determinati sistemi, un livello intermedio di prudenza associato a un rischio complessivo inferiore.

L'esistenza e la posizione di tale livello rappresentano ulteriori ipotesi da verificare empiricamente.

---

## 18. Il paradosso evolutivo della prudenza

La prudenza può essere interpretata non soltanto come conseguenza delle caratteristiche individuali, ma come parte di un meccanismo di retroazione sociale.

Si ipotizzi una comunità inizialmente caratterizzata da un'elevata disponibilità all'assunzione di rischi.

Le iniziative intraprese possono determinare sviluppo economico, accumulazione patrimoniale e consolidamento delle posizioni individuali.

L'accumulazione potrebbe modificare le preferenze decisionali, aumentando il valore attribuito alla conservazione.

L'aumento della prudenza potrebbe quindi tradursi nell'introduzione di misure protettive, nella riduzione della sperimentazione e in una maggiore resistenza al cambiamento.

La progressiva riduzione della capacità di adattamento potrebbe infine generare nuovi rischi.

Il ciclo ipotizzato è il seguente:

1. Ricerca di opportunità.
2. Assunzione del rischio.
3. Sviluppo e accumulazione.
4. Aumento del valore da proteggere.
5. Incremento della prudenza.
6. Riduzione della sperimentazione.
7. Possibile stagnazione e accumulazione di nuovi rischi.

Questo meccanismo viene denominato *paradosso evolutivo della prudenza*.

Una comunità potrebbe aumentare la propria vulnerabilità futura proprio in conseguenza del successo delle precedenti strategie di gestione del rischio.

Il meccanismo non implica l'esistenza di un ciclo storico inevitabile. Rappresenta una possibile dinamica endogena dei sistemi sociali.

---

## 19. Multidimensionalità e rischio sistemico

Il rischio non costituisce necessariamente una grandezza scalare.

Una comunità può ridurre il rischio sanitario aumentando quello economico, oppure ridurre il rischio tecnologico sacrificando opportunità di sviluppo.

Si può rappresentare il rischio individuale mediante un vettore:

**Rᵢ = (Rᵢ₁, Rᵢ₂, …, Rᵢₖ)**

La costruzione di un indicatore complessivo richiede una metrica comune oppure coefficienti espliciti di ponderazione.

Tali coefficienti introducono scelte valutative che devono essere rese trasparenti.

Inoltre, la riduzione del rischio medio non implica necessariamente una riduzione del rischio sistemico.

Una comunità può ridurre l'esposizione individuale adottando una tecnologia uniforme, aumentando tuttavia la probabilità di un fallimento simultaneo dovuto a una dipendenza comune.

La TMRM deve pertanto distinguere almeno:

- valore medio delle perdite attese;
- distribuzione del rischio nella popolazione;
- concentrazione delle esposizioni;
- correlazione tra rischi individuali;
- probabilità di perdite collettive catastrofiche.

La minimizzazione del rischio medio rappresenta soltanto una delle possibili proprietà della sicurezza di un sistema sociale.

---

## 20. Architettura complessiva della teoria

La TMRM può essere rappresentata mediante cinque livelli concatenati.

### Livello 1 — Individuale

Gli individui confrontano rischio e opportunità attraverso una funzione decisionale caratterizzata da un margine di prudenza.

### Livello 2 — Demografico

La distribuzione delle caratteristiche individuali determina la distribuzione aggregata delle preferenze decisionali.

### Livello 3 — Organizzativo

Le strutture di autorità, responsabilità e potere decisionale trasformano le preferenze individuali in decisioni collettive.

### Livello 4 — Materiale e istituzionale

Le decisioni collettive si sedimentano in infrastrutture, norme, procedure e strutture organizzative.

### Livello 5 — Evolutivo

Le strutture accumulate modificano il rischio effettivo, le opportunità disponibili, le condizioni patrimoniali e le preferenze delle generazioni successive.

La teoria assume quindi la forma di un sistema dinamico caratterizzato da retroazioni.

Le principali variabili sono:

| Simbolo | Grandezza |
|---|---|
| rᵢ | Margine individuale di prudenza |
| ρᵢ | Coefficiente individuale di prudenza |
| CPI | Prudenza aggregata della popolazione |
| Πⱼ | Prudenza effettiva dei decisori nel settore j |
| SPS | Firma sociale della prudenza |
| Mⱼ | Stock di misure protettive accumulate |
| R̄ | Rischio medio effettivo |
| Ō | Opportunità medie disponibili |
| Cₚ | Costo delle misure di prudenza |
| Oₚ | Opportunità perdute |

L'oggetto della teoria è costituito dalle relazioni causali tra tali variabili e dalla loro evoluzione temporale.

---

## 21. Ipotesi scientifiche

Le ipotesi iniziali della teoria vengono organizzate in quattro gruppi.

### 21.1 Ipotesi comportamentali

**H1 — Asimmetria decisionale**

Il margine medio di prudenza della popolazione è positivo in scenari decisionali standardizzati.

**H2 — Normalizzazione**

Il coefficiente relativo di prudenza presenta un grado di stabilità sufficiente a consentire confronti tra individui e popolazioni.

**H3 — Trasversalità**

Esiste una componente generale della prudenza osservabile in differenti domini decisionali.

### 21.2 Ipotesi demografiche

**H4 — Prudenza endogena**

Il margine di prudenza varia sistematicamente in funzione delle condizioni individuali.

**H5 — Patrimonio acquisito**

A parità di capacità di assorbire le perdite, l'aumento del valore delle posizioni acquisite può incrementare la preferenza per la conservazione.

**H6 — Orizzonte temporale**

La riduzione dell'orizzonte temporale percepito diminuisce la valorizzazione delle opportunità caratterizzate da benefici differiti.

**H7 — Composizione demografica**

La composizione demografica e patrimoniale della popolazione contribuisce a spiegare le differenze nella prudenza aggregata tra comunità.

### 21.3 Ipotesi sociali

**H8 — Manifestazione**

Una maggiore prudenza effettiva dei decisori è associata a una maggiore introduzione di misure protettive, a parità di altre condizioni.

**H9 — Sedimentazione**

Le misure protettive persistono oltre il periodo nel quale sono state introdotte, costituendo una forma di prudenza accumulata.

**H10 — Trasmissione**

Le strutture protettive ereditate influenzano le condizioni decisionali delle generazioni successive.

### 21.4 Ipotesi evolutive

**H11 — Minimizzazione emergente**

Sotto condizioni specificate, la prudenza individuale contribuisce, attraverso la sedimentazione sociale, alla riduzione del rischio medio.

**H12 — Costo della prudenza**

L'aumento della prudenza può comportare costi economici, organizzativi e perdite di opportunità.

**H13 — Saturazione**

In alcuni contesti, oltre una determinata soglia, l'incremento della prudenza può aumentare il rischio dell'inazione.

**H14 — Retroazione evolutiva**

L'accumulazione patrimoniale e istituzionale derivante dalle precedenti decisioni può modificare sistematicamente le preferenze decisionali future.

---

## 22. Falsificabilità

La TMRM intende configurarsi come una proposta scientifica empiricamente falsificabile.

Non sarebbe sufficiente affermare che le società tendono genericamente, nel lungo periodo, a ridurre il rischio.

Occorre formulare predizioni quantitative riferite a popolazioni, condizioni e intervalli temporali definiti prima dell'osservazione.

| Ipotesi | Possibile evidenza contraria |
|---|---|
| Asimmetria decisionale | Margine medio nullo o negativo negli scenari previsti |
| Trasversalità | Assenza sistematica di correlazione tra i domini decisionali |
| Prudenza endogena | Assenza di relazioni replicabili con le condizioni individuali |
| Effetto demografico | Incapacità della composizione demografica di spiegare differenze nella prudenza |
| Manifestazione sociale | Assenza di relazione tra prudenza dei decisori e misure introdotte |
| Sedimentazione | Mancanza di persistenza delle strutture protettive |
| Minimizzazione emergente | Incremento sistematico del rischio medio nelle condizioni specificate |
| Saturazione | Assenza dell'effetto previsto del rischio dell'inazione negli ambiti analizzati |

La mancata conferma di una singola ipotesi non comporta necessariamente la confutazione dell'intero quadro teorico.

La teoria dovrà tuttavia specificare quali ipotesi costituiscano il suo nucleo irrinunciabile e quali rappresentino estensioni accessorie.

Il nucleo fondamentale è costituito dall'asimmetria decisionale individuale e dalla sua capacità di produrre effetti collettivi misurabili sul rischio effettivo.

---

## 23. Metodologia e programma di ricerca

### Fase 1 — Validazione del modello individuale

Sviluppo del Prudence Threshold Test e misurazione sperimentale delle distribuzioni individuali della prudenza.

Obiettivo: verificare l'esistenza di una soglia media positiva e determinarne la stabilità.

### Fase 2 — Analisi demografica

Studio delle relazioni tra prudenza, età, patrimonio, responsabilità individuali e orizzonte temporale percepito.

Obiettivo: costruire un modello esplicativo della prudenza individuale.

### Fase 3 — Confronto tra comunità

Somministrazione del PTT a campioni rappresentativi di differenti popolazioni.

Obiettivo: verificare l'esistenza di differenze sistematiche nella prudenza aggregata e identificarne le determinanti.

### Fase 4 — Misurazione delle manifestazioni sociali

Costruzione della Social Prudence Signature mediante indicatori relativi a scuole, imprese, infrastrutture, sanità, amministrazioni e tecnologia.

Obiettivo: verificare la relazione tra preferenze decisionali e strutture osservabili.

### Fase 5 — Modellazione causale e dinamica

Analisi dei meccanismi attraverso cui la prudenza individuale e organizzativa modifica il rischio effettivo.

Obiettivo: identificare le condizioni nelle quali la minimizzazione emergente si verifica oppure viene meno.

### Fase 6 — Simulazione computazionale

Costruzione di modelli ad agenti caratterizzati da differenti soglie di prudenza, patrimoni, orizzonti temporali e capacità di apprendimento.

Gli agenti interagiscono, intraprendono iniziative, accumulano o perdono risorse e contribuiscono alla formazione delle strutture sociali.

Obiettivo: studiare se emergano spontaneamente configurazioni caratterizzate da una riduzione del rischio medio, senza incorporare tale obiettivo direttamente nelle funzioni decisionali degli agenti.

### Fase 7 — Validazione longitudinale

Osservazione delle medesime comunità nel corso del tempo.

Obiettivo: verificare la sedimentazione della prudenza, le retroazioni evolutive e l'eventuale insorgenza del paradosso della prudenza.

---

## 24. Relazione con le teorie esistenti

La TMRM si colloca all'intersezione di differenti discipline.

La teoria dell'utilità attesa fornisce un quadro formale per lo studio delle decisioni in condizioni di rischio.

La Prospect Theory descrive la valutazione asimmetrica delle perdite e dei guadagni.

La teoria della razionalità limitata considera le restrizioni cognitive e informative degli agenti.

Gli studi sullo status quo bias analizzano la preferenza per la conservazione della condizione corrente.

La teoria del ciclo di vita considera l'evoluzione delle scelte individuali in funzione dell'età e delle risorse disponibili.

La Socioemotional Selectivity Theory studia il rapporto tra orizzonte temporale percepito e modificazione delle priorità individuali.

La teoria evolutiva dei giochi e la teoria dei giochi a campo medio forniscono strumenti per rappresentare le interazioni strategiche e le dinamiche emergenti delle popolazioni.

La teoria dei sistemi complessi adattivi permette di studiare l'emergere di proprietà macroscopiche dall'interazione di agenti autonomi.

La teoria istituzionale analizza la formazione e l'evoluzione delle strutture che regolano le interazioni sociali.

La TMRM non rivendica come originali l'avversione al rischio, l'avversione alle perdite o la preferenza per lo stato corrente.

Il suo potenziale contributo specifico consiste nell'integrazione di tali fenomeni in un modello che colleghi:

1. Una soglia individuale misurabile di accettazione del cambiamento.
2. La sua distribuzione demografica e patrimoniale.
3. La trasformazione delle preferenze in decisioni organizzative.
4. La sedimentazione materiale e istituzionale della prudenza.
5. L'evoluzione del rischio medio effettivo.
6. L'emergere di rischi derivanti dall'eccesso di prudenza.

L'originalità scientifica di questa integrazione dovrà essere verificata attraverso una revisione sistematica della letteratura.

---

## 25. Neutralità normativa

La TMRM nasce come teoria descrittiva ed esplicativa, non come dottrina politica, morale o normativa.

Affermare che gli individui manifestino una preferenza per la prudenza non implica che tale preferenza sia sempre razionale o socialmente desiderabile.

Analogamente, affermare che una comunità tenda a ridurre determinate categorie di rischio non implica che debba necessariamente perseguire tale obiettivo.

L'assunzione del rischio può costituire una condizione essenziale per l'innovazione, l'esplorazione, la libertà individuale, il progresso economico e la capacità di adattamento.

Una società caratterizzata da un'elevata prudenza potrebbe essere più sicura rispetto ad alcuni fenomeni e contemporaneamente più vulnerabile rispetto ad altri.

La teoria non attribuisce pertanto un valore morale assoluto né alla prudenza né alla propensione al rischio.

---

## 26. Limiti della formulazione preliminare

La formulazione attuale presenta diversi problemi ancora aperti.

Il margine di prudenza potrebbe non costituire una grandezza individuale sufficientemente stabile.

La sua misurazione potrebbe incorporare fenomeni distinti quali avversione alle perdite, preferenza per lo stato corrente, percezione soggettiva delle probabilità e vincoli economici.

Il rapporto tra età, patrimonio e prudenza potrebbe essere non lineare e fortemente dipendente dal contesto.

Le manifestazioni sociali della prudenza potrebbero essere determinate in misura prevalente da fattori istituzionali, storici o tecnologici.

La presenza di infrastrutture protettive potrebbe costituire una risposta a un'esposizione al rischio particolarmente elevata, anziché una manifestazione di maggiore prudenza.

Le relazioni causali potrebbero inoltre operare in entrambe le direzioni: la prudenza può modificare il rischio, mentre il rischio può modificare la prudenza.

Infine, la riduzione del rischio medio non è necessariamente una conseguenza dell'avversione individuale al rischio.

La dimostrazione di tale relazione costituisce il problema centrale della teoria.

---

## 27. Conclusioni

La Teoria della minimizzazione del rischio medio propone di interpretare la prudenza individuale come una possibile forza emergente dell'evoluzione sociale.

Il suo punto di partenza è l'ipotesi che gli individui richiedano mediamente un surplus di opportunità rispetto al rischio assunto prima di accettare un cambiamento.

Tale surplus, denominato margine di prudenza, può variare in funzione delle condizioni individuali e della percezione delle opportunità future.

La distribuzione di queste caratteristiche all'interno di una popolazione contribuisce a determinarne le preferenze decisionali aggregate.

Attraverso le strutture organizzative e istituzionali, le decisioni individuali possono sedimentarsi sotto forma di norme, infrastrutture, procedure e sistemi protettivi.

La società diventa così un ambiente nel quale le generazioni successive operano all'interno delle conseguenze materiali e immateriali delle precedenti decisioni di prudenza.

Queste strutture possono ridurre il rischio effettivo, ma possono anche limitare le opportunità e la capacità di adattamento della comunità.

La prudenza contiene pertanto una possibile contraddizione interna: il suo successo può generare le condizioni per un incremento della vulnerabilità futura.

Il contributo della TMRM consiste nel proporre un quadro unitario per misurare, modellare e verificare queste dinamiche, partendo dalle preferenze individuali e arrivando all'evoluzione delle strutture sociali.

La teoria non assume che la storia delle società sia necessariamente orientata verso una progressiva riduzione del rischio.

Essa formula invece la congettura che la prudenza individuale costituisca una delle forze che concorrono a orientarla.

L'esistenza, l'intensità, le condizioni di funzionamento e i limiti di tale forza rappresentano l'oggetto del programma di ricerca.

---

## Bibliografia preliminare

- Arrow, K. J. (1971). *Essays in the Theory of Risk-Bearing*. Markham Publishing Company.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
- Beck, U. (1986). *Risikogesellschaft: Auf dem Weg in eine andere Moderne*. Suhrkamp.
- Carstensen, L. L., Isaacowitz, D. M., Charles, S. T. (1999). Taking time seriously: A theory of socioemotional selectivity. *American Psychologist*, 54(3), 165–181.
- Falk, A. et al. (2018). Global Evidence on Economic Preferences. *The Quarterly Journal of Economics*, 133(4), 1645–1692.
- Heal, G., Kunreuther, H. (2003). Interdependent Security. *Journal of Risk and Uncertainty*, 26, 231–249.
- Holland, J. H. (1995). *Hidden Order: How Adaptation Builds Complexity*. Addison-Wesley.
- Holt, C. A., Laury, S. K. (2002). Risk Aversion and Incentive Effects. *American Economic Review*, 92(5), 1644–1655.
- Kahneman, D., Tversky, A. (1979). Prospect Theory: An Analysis of Decision under Risk. *Econometrica*, 47(2), 263–291.
- Kahneman, D., Knetsch, J. L., Thaler, R. H. (1991). Anomalies: The Endowment Effect, Loss Aversion, and Status Quo Bias. *Journal of Economic Perspectives*, 5(1), 193–206.
- Lasry, J. M., Lions, P. L. (2007). Mean Field Games. *Japanese Journal of Mathematics*, 2, 229–260.
- Maynard Smith, J. (1982). *Evolution and the Theory of Games*. Cambridge University Press.
- Ostrom, E. (1990). *Governing the Commons*. Cambridge University Press.
- Popper, K. R. (1959). *The Logic of Scientific Discovery*. Hutchinson.
- Pratt, J. W. (1964). Risk Aversion in the Small and in the Large. *Econometrica*, 32(1/2), 122–136.
- Samuelson, W., Zeckhauser, R. (1988). Status Quo Bias in Decision Making. *Journal of Risk and Uncertainty*, 1, 7–59.
- Schelling, T. C. (1978). *Micromotives and Macrobehavior*. W. W. Norton.
- Simon, H. A. (1955). A Behavioral Model of Rational Choice. *The Quarterly Journal of Economics*, 69(1), 99–118.
- Von Neumann, J., Morgenstern, O. (1944). *Theory of Games and Economic Behavior*. Princeton University Press.

---

**Nota sullo stato della ricerca**

Il presente manuscript costituisce la formulazione preliminare della Teoria della minimizzazione del rischio medio. Le ipotesi, gli indicatori, gli strumenti sperimentali e i modelli matematici proposti non costituiscono risultati empiricamente validati. La pubblicazione ha lo scopo di rendere esplicita la formulazione teorica e definire un programma di ricerca suscettibile di verifica, critica e sviluppo.
