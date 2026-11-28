# De RCE CHO MCP-connector / The RCE CHO MCP connector

**Nederlands** | [English](#english)

---

## Nederlands

RIJKSDIENST VOOR HET CULTUREEL ERFGOED 

**De RCE CHO MCP-connector** 

**Wat het is, waarom het nodig is en hoe het werkt** 

_Achtergrondnotitie · juli 2026, bijgewerkt november 2026 (v0.7.0-beta) Opgesteld voor collega's zonder technische achtergrond_ Joop Vanderheiden 

### 1. In het kort 

De RCE CHO MCP-connector is een zelfgebouwde softwarekoppeling die een AI-assistent, bijvoorbeeld Mistral, ChatGPT of Claude, rechtstreeks toegang geeft tot de beschikbare cultureel-erfgoeddata van de Rijksdienst voor het Cultureel Erfgoed. Zonder toegang tot een externe bron werkt een taalmodel met de context uit het gesprek en met kennis uit zijn training. Het kan dan niet zelfstandig vaststellen wat op dit moment in de RCE-data staat. Met de connector kan dezelfde AI gericht vragen stellen aan het echte RCE-systeem en de antwoorden benutten voor analyses, rapportages en kaarten. 

Dit document legt uit welk probleem de connector oplost, waarom linked open data daarvoor geschikt is, hoe de verbinding werkt en welke gereedschappen beschikbaar zijn. 

### 2. Het probleem dat dit oplost 

Een taalmodel bevat geen actuele, volledige kennis van het rijksmonumentenregister of Archis. Het weet niet vanzelf welke monumenten precies zijn geregistreerd, welke gegevens daarbij horen of hoe die zich verhouden tot andere registraties. Dat is geen tekortkoming. Zulke informatie verandert voortdurend en hoort niet in het statische geheugen van een taalmodel thuis. 

De gebruikelijke werkwijze vraagt vaak om exports naar Excel, een ETL-traject of een tussenstap via GIS-software. Elke schakel kost tijd en kan fouten introduceren. Bovendien kan een afzonderlijke gegevenskopie verouderen. 

De MCP-connector maakt veel handmatige exports en technische tussenstappen voor verkennende vragen en analyses overbodig. De AI kan de vraag rechtstreeks aan de beschikbare bron voorleggen. Voor bulkverwerking, archivering, reproduceerbare analyses en zware ruimtelijke bewerkingen kunnen exports, ETL of GIS nog steeds nodig zijn. 

### 3. Wat is het Model Context Protocol? 

Het Model Context Protocol, afgekort MCP, is een open standaard voor de communicatie tussen AI-toepassingen en externe systemen. Het protocol is eind 2024 door Anthropic geïntroduceerd en eind 2025 ondergebracht bij een onafhankelijke stichting onder de Linux Foundation. 

MCP pakt het zogeheten N-maal-M-probleem aan. Zonder gezamenlijke standaard moet elke combinatie van een AI-toepassing en een databron afzonderlijk worden geprogrammeerd. Bij tien AI-toepassingen en tien databronnen kunnen zo honderd onderhoudsgevoelige koppelingen ontstaan. 

MCP spreekt één gedeelde manier af waarop een databron zich aan een AI kan presenteren: welke acties zijn mogelijk, welke gegevens zijn daarvoor nodig en welk resultaat komt terug. De vergelijking met USB helpt: vóór standaarden zoals USB had ieder apparaat zijn eigen stekker en besturingssoftware. MCP probeert voor AI-koppelingen een vergelijkbare gemeenschappelijke aansluiting te bieden. 

In de praktijk bestaat een MCP-verbinding uit twee kanten: 

- **De client:** de AI-toepassing die namens de gebruiker een vraag wil stellen, bijvoorbeeld Claude, ChatGPT of een ontwikkelomgeving. 

- **De server:** een zelfstandig programma dat een specifieke databron kan bevragen en daarvoor een menu van acties aanbiedt. Binnen MCP heten die acties tools. 

Elke tool is een vooraf ontworpen en geteste handeling, zoals een zoekopdracht uitvoeren, een telling opvragen of coördinaten omrekenen. De client hoeft niet te weten hoe de tool intern werkt. Hij moet wel de juiste tool kiezen en de benodigde parameters invullen. 

In beginsel kan iedere MCP-geschikte client dezelfde tools gebruiken. In de praktijk verschillen clients in hun ondersteuning voor verbindingen, authenticatie, rechten, limieten en presentatie van resultaten. 

MCP bevat zelf geen inhoudelijke data. Het protocol regelt alleen hoe client en server met elkaar communiceren. De inhoudelijke waarde komt uit de databronnen en uit de tools die daarop zijn gebouwd. 

##### **Kort gezegd** 

Zonder een bronkoppeling kan een AI niet zelfstandig vaststellen wat nu in het RCE-systeem staat. Met de MCP-connector kan de AI de bron tijdens het gesprek bevragen en het resultaat direct verwerken. 

### 4. Waarom dit juist op linked open data goed werkt 

Een MCP-koppeling is de transportlaag. Of een AI er zinvol mee kan werken, hangt af van de manier waarop de onderliggende data is georganiseerd. Veel open overheidsinformatie staat in pdf-bestanden, vrije tekst of spreadsheets zonder eenduidig vastgelegde betekenis. Een AI kan daar tekst uit halen, maar moet de structuur en betekenis deels afleiden. 

Bij de RCE ligt dat anders. De cultureel-erfgoeddata wordt als linked open data gepubliceerd. Objecten en begrippen krijgen een unieke identiteit, meestal in de vorm van een URI. Relaties tussen objecten liggen expliciet vast in een datamodel. Daardoor kan software niet alleen woorden herkennen, maar ook vaststellen welk object of begrip bedoeld wordt en hoe gegevens met elkaar samenhangen. 

De structuur volgt niet alleen uit lijsten met termen, definities en synoniemen. Zulke begrippenlijsten horen bij thesauri, zoals de CHT of het ABR in het landelijke Termennetwerk. De structuur van CHO wordt daarbij beschreven door een ontologie: een formeel datamodel dat vastlegt welke soorten objecten bestaan, welke eigenschappen en relaties zij kunnen hebben en welk type waarden daarbij hoort. 

Een ontologie beschrijft niet alleen de technische structuur van de data. Zij legt ook domeinkennis vast: welke soorten erfgoedobjecten en gebeurtenissen worden onderscheiden, welke relaties betekenisvol zijn en welke gevolgtrekkingen uit die relaties mogelijk zijn. De feitelijke kennis over een afzonderlijk monument staat in de data, bijvoorbeeld welke functie het heeft, bij welke gebeurtenis een datering hoort 

en van welk complex het deel uitmaakt. De ontologie bepaalt hoe die feiten betekenis krijgen en hoe software ze in samenhang kan interpreteren. 

Een triple zoals “<monument-1234> ceo:heeftMonumentnummer ‘87154563’” past dit model toe (een fictief voorbeeld, niet een bestaand monument of monumentnummer). De eigenschap ceo:heeftMonumentnummer is geen los begrip met alleen een omschrijving. Zij legt formeel vast dat een monument een monumentnummer kan hebben. Die voorspelbare structuur maakt gerichte SPARQL-vragen en controleerbare antwoorden mogelijk. 

Dit is het principe dat het project draagt en dat ook richting het management, tot en met CIO-niveau, is toegelicht: open, zorgvuldig gemodelleerde linked data vormt een belangrijke voorwaarde voor betrouwbare AI-ondersteuning. Zonder gedeelde ontologie, duurzame identificatie en bevraagbare brondata blijft een AI-koppeling sterk afhankelijk van losse tekst en interpretatie. 

### 5. Drie koppelingen, drie databronnen 

Er zijn drie zelfgebouwde MCP-verbindingen actief. Ze volgen hetzelfde basisprincipe, maar blijven bewust van elkaar gescheiden. Elke bron heeft eigen technische kenmerken, releases en foutscenario's. Kleine connectors zijn eenvoudiger te bouwen, testen en onderhouden dan één grote koppeling waarin alle bronlogica verweven raakt. 

###### **INTERNE BRON** 

##### **RCE CHO MCP-connector** 

Deze connector staat centraal in dit document. Hij richt zich op de cultureel-erfgoeddata van de RCE, waaronder rijksmonumenten en andere cultuurhistorische objecten. 

###### **EXTERNE BRONNEN** 

##### **NL-GOV-MCP** 

NL-GOV-MCP, ook aangeduid als NL-MCP, ontsluit verschillende Nederlandse overheidsbronnen via een uniforme interface. Voorbeelden zijn de Basisregistratie Adressen en Gebouwen, energielabelgegevens uit EP-Online, cijfers van het CBS, weergegevens van het KNMI en documenten van de Tweede Kamer. Hierdoor kunnen gegevens uit meerdere bronnen binnen één vraag worden geraadpleegd en gecombineerd. 

##### **Kadaster MCP** 

De Kadaster MCP-connector verbindt met de Kadaster Kennisgraaf. Deze bron bevat onder meer perceelen beperkingengegevens en vormt een aanvulling op de RCE-data. Een toepassing is het vergelijken van rijksmonumenten met kadastrale beperkingenregistraties. 

Voor de gebruiker kunnen de drie connectors als één samenhangend geheel aanvoelen. Een AI-client kan tijdens één gesprek tussen de bronnen schakelen, afhankelijk van de vraag en van de beschikbare tools. 

### 6. De RCE CHO MCP-connector nader bekeken 

De connector is zelf ontwikkeld en online gehost op Render. De broncode is openbaar in te zien op GitHub, zodat anderen de werking kunnen bekijken. 

CHO staat voor ‘cultuurhistorisch object’: de gedeelde, domeinneutrale aanduiding voor het object waarover de RCE publiceert — een rijksmonument, een archeologische vondst, een vondstlocatie, een complex of een archeologisch onderzoeksgebied, ongeacht of dat object nu vanuit de archeologie, het gebouwde erfgoed, het landschap of het roerend erfgoed wordt beschreven. De gegevens over die objecten worden gepubliceerd in de dataset CHO-KENNIS, onderdeel van de Linked Data Voorziening (LDV) van de RCE. 

De structuur en betekenis van die gegevens worden bepaald door de Cultureel Erfgoed Ontologie, afgekort CEO. Deze ontologie beschrijft welke soorten objecten worden onderscheiden, zoals Monument, Gebeurtenis en Complex, en welke eigenschappen en relaties mogelijk zijn. Voorbeelden zijn een monumentnummer, een functie, een datering of een relatie met een gemeente. 

Technisch bestaat de dataset uit miljoenen verbonden feiten, triples genoemd. Iedere triple heeft een onderwerp, een relatie en een waarde of ander object. Samen vormen deze triples een kennisgraaf. SPARQL is de vraagtaal waarmee die graaf wordt bevraagd, vergelijkbaar met de rol van SQL bij tabelvormige databases. 

### 7. Hoe werkt het, stap voor stap 

1. Een gebruiker stelt in gewone taal een vraag aan een AI-client, bijvoorbeeld: “Hoeveel rijksmonumenten staan er in Gouda zonder energielabel?” 

2. De AI kiest een passende tool en vult de benodigde parameters in. 

3. Afhankelijk van de tool bouwt de connector de technische zoekopdracht op of voert hij een aangeleverde SPARQL-query uit. 

4. De connector stuurt de zoekopdracht naar de beschikbare RCE-server of, wanneer de vraag daarom vraagt, naar een andere gekoppelde bron. 

5. De bron verwerkt de zoekopdracht en stuurt het resultaat terug. 

6. De connector geeft het resultaat door aan de AI-client, die het kan vertalen naar een leesbaar antwoord, een tabel, een rapport of een kaart. 

De connector houdt geen afzonderlijke lokale kopie van de volledige brondata bij. Een vraag wordt rechtstreeks aan de beschikbare bron voorgelegd. Het antwoord weerspiegelt daardoor de stand van die bron op het moment van bevragen, rekening houdend met de beschikbaarheid en actualisering van de bron zelf. 

### 8. De tools van de RCE CHO-connector 

De RCE CHO-connector biedt op dit moment 32 acties aan. De NL-GOV- en Kadaster-connectors hebben een vergelijkbare set, toegespitst op hun eigen bronnen. Elke tool vormt een vaste bouwsteen voor een specifieke taak. De tools van de RCE CHO-connector vallen in vijf groepen uiteen. 

#### A. De data en ontologie verkennen 

Deze tools helpen om vast te stellen welke objecttypen, eigenschappen, relaties en deelverzamelingen beschikbaar zijn voordat een concrete datavraag wordt uitgevoerd. 

- **Ontology search:** zoekt een klasse of eigenschap op naam of trefwoord. 

- **Ontology describe class en Ontology describe property:** beschrijven hoe een klasse of eigenschap in het datamodel is gedefinieerd. 

- **Ontology statistics:** geeft een overzicht van het aantal klassen en eigenschappen in de ontologie. 

- **Explore class:** onderzoekt welke relaties er vanuit een klasse vertrekken en waar die naartoe leiden. 

- **Explore incoming:** onderzoekt vanuit welke klassen, en via welke relaties, er naar instanties van een klasse of resource wordt verwezen. 

- **Graphs list:** toont de named graphs waarin de data is verdeeld. 

- **Verwijzingen:** geeft de links naar de Linked Data Voorziening van de RCE (de website en de SPARQL-endpoints per dataset) en naar de CEO-ontologie, zodat de herkomst van een antwoord na te gaan is. 

- **Dataset statistics, Class instance counts en Property usage counts:** geven tellingen van objecten, typen en gebruikte eigenschappen. 

- **Describe resource uri:** toont de beschikbare gegevens van één specifieke resource. 

#### B. Vragen stellen aan de data 

Deze tools voeren zoekopdrachten uit op de beschikbare databank. 

- **Query sparql:** voert een SPARQL-query uit en geeft het resultaat in een leesbare vorm terug. Verwijst de query naar een graph van een van de aparte gegevensbestanden (Beeldbank, bibliotheek, maritiem of gemeentegeschiedenis), dan stuurt de connector hem zelf naar het juiste endpoint. 

- **Query sparql json:** voert dezelfde soort query uit en levert technische JSON-uitvoer voor verdere verwerking. 

- **Query sparql geojson:** levert geografische resultaten in GeoJSON, zodat ze op een kaart kunnen worden getoond. 

- **Query sparql mass:** bevraagt een apart gegevensbestand over maritiem erfgoed (scheepswrakken), met een eigen vraagtaalstructuur die niet samenvalt met de reguliere RCE CHO-gegevens. 

- **Query sparql afbeeldingen:** bevraagt het aparte gegevensbestand van de Beeldbank van de RCE (foto's, bouwtekeningen en prenten), inclusief maker, datum, licentie en de koppeling met rijksmonumenten. 

- **Query sparql bibliotheek:** bevraagt de aparte bibliotheekcatalogus van de RCE (boeken en tijdschriftartikelen), met onderwerpen, plaatsen en verwijzingen naar rijksmonumenten. 

- **Query sparql gemeentegeschiedenis:** bevraagt de officiële gemeentegeschiedenis van Nederland vanaf 1812: wanneer een gemeente is ontstaan of opgeheven, waarin zij is opgegaan, en hoe de gemeentegrens op een bepaald moment liep. 

#### C. Begrippen herkennen en vertalen 

Deze tools ondersteunen de koppeling tussen woorden van gebruikers, officiële begrippen en URI's. Dat is nodig wanneer registraties verschillende labels, afkortingen of identificaties gebruiken. 

- **Resolve concept label:** vertaalt een label naar de officiële conceptvermelding binnen een gekozen deelverzameling. 

- **Lookup termennetwerk uri en Zoek concept termennetwerk:** zoeken begrippen en URI's in het landelijke Termennetwerk. 

- **Semantics describe topic en Semantics list topics:** geven uitleg over de interpretatie van onderdelen van de dataset, zoals dubbel voorkomende objecten of de betekenis van dateringen. 

#### D. Kwaliteit en querybetrouwbaarheid 

Deze tools verkleinen de kans op zoekvragen die technisch geldig lijken, maar door bekende model- of queryfouten een leeg, onvolledig of misleidend resultaat opleveren. 

- **Validate query en Validate query structured:** controleren een zoekvraag vooraf op bekende valkuilen en veelgemaakte fouten. 

- **Convert rd to wgs84:** rekent Nederlandse rijksdriehoekscoördinaten om naar WGS84-coördinaten voor kaartgebruik. 

- **Ping:** controleert of de verbinding met de connector beschikbaar is. 

#### E. Gemeenten, oppervlakte en kadaster 

Deze tools bundelen een veelgevraagde combinatie van stappen (een gemeente eenduidig herkennen, de juiste gegevensverzameling kiezen, een gangbare filtering toepassen) tot één betrouwbare aanroep, zodat die niet telkens apart en foutgevoelig hoeft te worden opgebouwd. 

- **Resolve gemeente:** herkent een gemeentenaam eenduidig, ook wanneer een gelijknamige provincie of historische gemeente voor verwarring zou kunnen zorgen. Meldt daarbij of een gemeente door een herindeling is opgeheven, in welke gemeente zij is opgegaan en welke voorgangers een gemeente heeft. 

- **Monumenten in gemeente:** telt en toont rijksmonumenten in een gekozen gemeente, inclusief de juridische status. Werkt ook voor archeologische objecten binnen die gemeente, zoals archeologische onderzoeksgebieden en vondstlocaties. Omdat de gemeentekoppeling in de brondata bij herindelingen niet volledig is bijgewerkt, telt deze tool de opgeheven voorgangers van een gemeente standaard mee en toont de uitsplitsing. 

- **Grootste monumenten oppervlakte:** berekent en rangschikt monumenten op oppervlakte, rechtstreeks vanuit de beschikbare geometrie. 

- **Percelen via spatial join:** bepaalt welke kadastrale percelen een rijksmonument daadwerkelijk overlapt, onafhankelijk van RCE's eigen kadasterkoppeling, die niet altijd volledig is. 

### 9. Betrouwbaarheid als ontwerpprincipe 

Betrouwbaarheid begint bij de kwaliteit en structuur van de brondata. Daarnaast biedt de connector tools waarmee zoekvragen gecontroleerd kunnen worden op bekende technische en semantische valkuilen. Juist een query die geen foutmelding geeft, maar stilzwijgend niets of iets verkeerds retourneert, vormt een risico. 

De validate-tools kunnen daarom een expliciete controlestap uitvoeren voordat een zoekvraag wordt uitgevoerd. Het is aan de AI-client om die stap daadwerkelijk aan te roepen; de connector dwingt dit niet standaard af. Deze validatie verkleint de kans op bekende fouten. Zij garandeert niet dat ieder antwoord inhoudelijk juist of volledig is en vervangt geen beoordeling van de vraagstelling, de brondata en de uitkomst. 

Andere aandachtspunten blijven bestaan, zoals onvolledige brondata, verschillen tussen registraties, onverwachte modellering of een technisch correcte query die niet precies de bedoelde selectie uitvoert. De connector maakt zulke analyses sneller en beter controleerbaar, maar neemt de verantwoordelijkheid voor interpretatie niet weg. 

### 10. Beheer en randvoorwaarden 

Beheer, verantwoordelijkheden en randvoorwaarden zijn op het moment van schrijven nog niet vastgelegd; dit traject is voorzien voor het najaar van 2026. Voor collega's en management zijn dit logische vragen die deze sectie op dat moment zal beantwoorden: 

- Wie beheert de connector? 

- Wie beheert de tools? 

- Wie beoordeelt wijzigingen? 

- Welke beschikbaarheid wordt nagestreefd? 

- Wat gebeurt er wanneer een bron verandert? 

- Welke resultaten mogen als beslisinformatie worden gebruikt? 

- Worden vragen of resultaten gelogd? 

- Zijn er privacy- of beveiligingsrisico's? 

De broncode is openbaar in te zien op GitHub, maar de precieze voorwaarden daarvan zijn nog niet uitgewerkt. Zodra deze afspraken zijn vastgesteld, worden hier in elk geval opgenomen: 

- de repository; 

- de licentie; 

- de eigenaar of beheerder; 

- de status: prototype, pilot of productie; 

- de wijze van bijdragen; 

- het versiebeheer. 

_Deze notitie beschrijft de connector op hoofdlijnen. Het document legt uit wat de connector doet en waarom die aanpak relevant is. Het is geen technische handleiding of formele beheerbeschrijving._ 

### Bijlage A. Praktijkvoorbeelden 

De praktijkvoorbeelden zijn hier als bijlage opgenomen om de hoofdtekst compact te houden. Voor elk voorbeeld staat: wat het is, welke bronnen worden gecombineerd, waarom het relevant is, en een link naar de volledige versie. 

##### **1. Pand-oppervlakte-kaart** 

**Wat het is:** Eén statisch HTML-bestand waarmee je op adres of op rijksmonumentnummer kunt zoeken en direct naar het bijbehorende pand springt. 

**Bronnen:** de BAG-geometrie (voor de footprint-oppervlakte van een pand), het rijksmonumentenregister (om te zien of een pand een rijksmonument is, met een link naar het register) en EP-Online (voor een snelkoppeling naar het energielabel). 

**Waarom relevant:** één plek om oppervlakte, monumentstatus en energielabel van een pand te checken, zonder meerdere systemen te hoeven doorzoeken. 

**Link:** <u>https://jolietjakeblues.github.io/footprint/</u> 

##### **2. Energielabelmonitor** 

**Wat het is:** een monitor die energielabels koppelt aan gebouwen. 

**Bronnen:** EP-Online (energielabels) en de BAG (verblijfsobject-id's). 

**Waarom relevant:** laat direct zien welke panden een verouderd of ontbrekend label hebben, per gemeente of wijk; relevant voor verduurzamingsopgaven en om te signaleren waar datakwaliteit in de basisregistraties tekortschiet. 

**Link:** <u>https://jolietjakeblues.github.io/energielabel/</u> 

_Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/67d505f1-2900-4bfe-b8dd-074b25c45a9f</u> 

##### **3. Archeologiemonitor Zuid-Holland** 

**Wat het is:** een monitor van archeologische waarden en verwachtingen in Zuid-Holland. 

**Bronnen:** archeologische waarden- en verwachtingskaarten en gegevens over ruimtelijke ontwikkelingen in de provincie (concrete bronvermelding volgt zodra vastgesteld). 

**Waarom relevant:** maakt vroeg in planprocessen zichtbaar waar archeologisch onderzoek of bescherming nodig is, voordat een project vastloopt op vondsten in de grond. 

**Link:** <u>https://jolietjakeblues.github.io/ArcheologieMonitorZuid-Holland/</u> _Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/8a27e3e0-d5bd-4892-80ee-b6bc9cbc4b12</u> 

##### **4. Stikstof Boerderijen Gelderland Natura2000** 

**Wat het is:** een monitor van werkende monumentale boerderijen in Gelderland. 

**Bronnen:** CHO (monumentale boerderijen) en de begrenzingen van Natura 2000-gebieden. 

**Waarom relevant:** toont welke boerderijen op korte afstand van beschermde natuurgebieden liggen; relevant voor het stikstofdossier en de relatie tussen agrarische activiteit en natuurbescherming. 

**Link:** <u>https://jolietjakeblues.github.io/StkstofGelderland/</u> 

_Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/c6e34093-dbf7-4464-a493-90c1b5af3d96</u> 

##### **5. Verdichtingsmonitor Dordrecht** 

**Wat het is:** een monitor van bouwactiviteit binnen de beschermde stadsgezichten van Dordrecht. 

**Bronnen:** CHO (beschermde stadsgezichten) en gegevens over bouwactiviteit binnen dat gebied (concrete bronvermelding volgt zodra vastgesteld). 

**Waarom relevant:** brengt in beeld waar wordt bijgebouwd, verbouwd of gesloopt binnen beschermd gebied; belangrijk om de balans tussen verdichtingsopgave en erfgoedbescherming te bewaken en tijdig spanning te signaleren. 

**Link:** <u>https://jolietjakeblues.github.io/StadsgezichtenDordrecht/</u> _Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/4432c591-a8a1-47ca-ad71-2131fac194c2</u> 

##### **6. Grondwatermonitor Gouda** 

**Wat het is:** een monitor van grondwaterstanden in de historische binnenstad van Gouda, inmiddels in twee versies: een eerste versie en een doorontwikkelde versie 2 met verbeterde weergave en aanvullende metingen. 

**Bronnen:** grondwatermeetgegevens en gegevens over bodemtype en ondergrond van de historische binnenstad. 

**Waarom relevant:** schommelende grondwaterstanden bedreigen de funderingen van monumentale panden op houten palen; te laag water betekent paalrot. Vroegtijdig signaleren maakt tijdige maatregelen mogelijk. 

##### **Versie 1** 

**Link:** <u>https://jolietjakeblues.github.io/GrondwaterGouda_1/</u> 

_Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/82b3493b-636f-4dce-b815-581d60694bd1</u> 

##### **Versie 2 (doorontwikkeld)** 

**Link:** <u>https://jolietjakeblues.github.io/GrondwaterGouda_2/</u> 

_Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/f3547312-0d4b-4a0b-ad81-66d96fee5d0</u> 

##### **7. Stapeling van publiekrechtelijke beperkingen op rijksmonumentpercelen** 

**Wat het is:** een analyse van rijksmonumentpercelen die naast de erfgoedbeperking ook nog andere wettelijke beperkingen dragen. 

**Bronnen:** CHO (rijksmonumentpercelen) en de BRK-PB (publiekrechtelijke beperkingenregistraties, zoals bodemsanering of natuurbescherming), samengebracht via de Kadaster Kennisgraaf. 

**Waarom relevant:** van de 88.621 percelen met een monumentbeperking heeft 18,5% nog minstens één andere beperking. Vooral het cluster bodem- en natuurbeperkingen (samen bijna 5.000 percelen) valt op; een mogelijke verklaring is dat dit samenhangt met industrieel erfgoed met een verontreinigingsverleden. Deze percelen vallen niet geïsoleerd onder het erfgoedregime maar onder meerdere wetten tegelijk, waardoor vergunning- en handhavingstrajecten al snel meerdere loketten raken. 

**Peildatum en bron:** 6 juli 2026; RCE CHO SPARQL-endpoint gecombineerd met de Kadaster Kennisgraaf (KKG). 

**Link:** <u>https://jolietjakeblues.github.io/Stapeling-van-publiekrechtelijke-beperkingen-oprijksmonumentpercelen/</u> 

##### **8. Industriële monumenten en bodembeperkingen** 

**Wat het is:** een vervolganalyse op voorbeeld 7, die onderzoekt of rijksmonumenten met een bodemgerelateerde publiekrechtelijke beperking vaker een industriële functie hebben dan rijksmonumenten in het algemeen. 

**Bronnen:** het RCE CHO SPARQL-endpoint (functienaam en juridische status) en de bodem-subset uit de stapelingsanalyse van 6 juli 2026 (voorbeeld 7), die op zijn beurt op de Kadaster Kennisgraaf draait. 

**Waarom relevant:** van de 2.436 rijksmonumenten met een bodemgerelateerde beperking heeft 9,1% tot 16,1% een industriële functie, afhankelijk van een smalle of bredere afbakening van ‘industrieel’. Bij alle 63.097 rijksmonumenten met een geregistreerde functienaam is dat 3,6% tot 11,0%. Dit betekent dat industriële functies in deze groep duidelijk vaker voorkomen dan gemiddeld: een factor 2,5 respectievelijk 1,5 oververtegenwoordiging, in beide gevallen statistisch significant (getoetst met een tweeproporties z- toets). De afbakening van ‘industrieel’ is een eigen indeling, geen officiële RCE-typering, en het gaat om een samenhang, geen aangetoonde oorzaak: de beperking kan aan de locatie hangen, niet aan het gebouw zelf. **Peildatum en bron:** juli 2026; RCE CHO SPARQL-endpoint, vervolg op de stapelingsanalyse van 6 juli 2026. **Link:** <u>https://jolietjakeblues.github.io/Bodembeperkingen/</u> 

_Ontwikkelversie (Claude-artifact):_ <u>https://claude.ai/public/artifacts/44999b6b-5aee-4bb8-b4bf-485eab2300f7</u> 

---

## English

CULTURAL HERITAGE AGENCY OF THE NETHERLANDS 

**The RCE CHO MCP connector** 

**What it is, why it is needed and how it works** 

_Background note · July 2026, updated November 2026 (v0.7.0-beta) Prepared for colleagues without a technical background_ Joop Vanderheiden 

### 1. In brief 

The RCE CHO MCP connector is a self-built software link that gives an AI assistant, for example Mistral, ChatGPT or Claude, direct access to the available cultural heritage data of the Cultural Heritage Agency of the Netherlands (RCE). Without access to an external source, a language model works with the context from the conversation and with knowledge from its training. It cannot then independently establish what is currently in the RCE data. With the connector, the same AI can put targeted questions to the actual RCE system and use the answers for analyses, reports and maps. 

This document explains which problem the connector solves, why linked open data is suited to it, how the connection works and which tools are available. 

### 2. The problem this solves 

A language model does not contain current, complete knowledge of the rijksmonumenten register or Archis. It does not automatically know which monuments are registered exactly, which data belong to them or how these relate to other registrations. That is not a shortcoming. Such information changes constantly and does not belong in the static memory of a language model. 

The usual way of working often calls for exports to Excel, an ETL process or an intermediate step via GIS software. Every link in that chain costs time and can introduce errors. In addition, a separate copy of the data can become outdated. 

The MCP connector makes many manual exports and technical intermediate steps unnecessary for exploratory questions and analyses. The AI can put the question directly to the available source. For bulk processing, archiving, reproducible analyses and heavy spatial operations, exports, ETL or GIS may still be needed. 

### 3. What is the Model Context Protocol? 

The Model Context Protocol, abbreviated MCP, is an open standard for communication between AI applications and external systems. The protocol was introduced by Anthropic at the end of 2024 and, at the end of 2025, placed with an independent foundation under the Linux Foundation. 

MCP addresses the so-called N-times-M problem. Without a common standard, every combination of an AI application and a data source has to be programmed separately. With ten AI applications and ten data sources, that can result in a hundred links that are costly to maintain. 

MCP defines one shared way in which a data source can present itself to an AI: which actions are possible, which data are needed for them and which result comes back. The comparison with USB helps: before standards such as USB, every device had its own plug and control software. For AI links, MCP tries to offer a similar common connection. 

In practice, an MCP connection has two sides: 

- **The client:** the AI application that wants to ask a question on behalf of the user, for example Claude, ChatGPT or a development environment. 

- **The server:** a standalone program that can query a specific data source and offers a menu of actions for that purpose. Within MCP, those actions are called tools. 

Each tool is a pre-designed and tested operation, such as running a search, requesting a count or converting coordinates. The client does not need to know how the tool works internally. It does have to choose the right tool and fill in the required parameters. 

In principle, any MCP-capable client can use the same tools. In practice, clients differ in their support for connections, authentication, permissions, limits and presentation of results. 

MCP itself contains no substantive data. The protocol only governs how client and server communicate with each other. The substantive value comes from the data sources and from the tools built on top of them. 

##### **In short** 

Without a link to the source, an AI cannot independently establish what is currently in the RCE system. With the MCP connector, the AI can query the source during the conversation and process the result directly. 

### 4. Why this works particularly well on linked open data 

An MCP link is the transport layer. Whether an AI can work with it meaningfully depends on how the underlying data is organised. A lot of open government information is in PDF files, free text or spreadsheets without an unambiguously defined meaning. An AI can extract text from those, but has to infer the structure and meaning in part. 

At the RCE, this is different. The cultural heritage data is published as linked open data. Objects and concepts receive a unique identity, usually in the form of a URI. Relationships between objects are explicitly recorded in a data model. As a result, software can not only recognise words, but also establish which object or concept is meant and how data relate to each other. 

The structure does not follow only from lists of terms, definitions and synonyms. Such lists of concepts belong to thesauri, such as the CHT or the ABR in the national Termennetwerk. The structure of CHO is described by an ontology: a formal data model that defines which kinds of objects exist, which properties and relationships they can have and which type of values go with them. 

An ontology does not only describe the technical structure of the data. It also captures domain knowledge: which kinds of heritage objects and events are distinguished, which relationships are meaningful and which inferences can be drawn from those relationships. The actual knowledge about an individual monument is in the data, for example which function it has, which event a dating belongs to and which complex it is part of. The ontology determines how those facts acquire meaning and how software can interpret them in context. 

A triple such as “<monument-1234> ceo:heeftMonumentnummer ‘87154563’” applies this model (a fictitious example, not an existing monument or monument number). The property ceo:heeftMonumentnummer is not a loose concept with only a description. It formally records that a monument can have a monument number. That predictable structure makes targeted SPARQL queries and verifiable answers possible. 

This is the principle that carries the project and that has also been explained to management, up to and including CIO level: open, carefully modelled linked data is an important precondition for reliable AI support. Without a shared ontology, durable identification and queryable source data, an AI link remains heavily dependent on loose text and interpretation. 

### 5. Three connectors, three data sources 

Three self-built MCP connections are active. They follow the same basic principle, but are deliberately kept separate from one another. Each source has its own technical characteristics, releases and failure scenarios. Small connectors are easier to build, test and maintain than one large link in which all source logic becomes entangled. 

###### **INTERNAL SOURCE** 

##### **RCE CHO MCP connector** 

This connector is the focus of this document. It concentrates on the cultural heritage data of the RCE, including rijksmonumenten and other cultural heritage objects. 

###### **EXTERNAL SOURCES** 

##### **NL-GOV-MCP** 

NL-GOV-MCP, also referred to as NL-MCP, opens up various Dutch government sources through a uniform interface. Examples are the Basisregistratie Adressen en Gebouwen (the Dutch basic registration of addresses and buildings), energy label data from EP-Online, figures from CBS, weather data from the KNMI and documents of the Tweede Kamer (the Dutch House of Representatives). This makes it possible to consult and combine data from multiple sources within a single question. 

##### **Kadaster MCP** 

The Kadaster MCP connector connects to the Kadaster Kennisgraaf (Kadaster Knowledge Graph). This source contains, among other things, parcel and restriction data and is a supplement to the RCE data. One application is comparing rijksmonumenten with cadastral restriction registrations. 

To the user, the three connectors can feel like one coherent whole. An AI client can switch between the sources during a single conversation, depending on the question and on the available tools. 

### 6. A closer look at the RCE CHO MCP connector 

The connector was developed in-house and is hosted online on Render. The source code is publicly viewable on GitHub, so that others can examine how it works. 

CHO stands for ‘cultural heritage object’ (cultuurhistorisch object): the shared, domain-neutral designation for the object the RCE publishes about — a rijksmonument, an archaeological find, a find location, a complex or an archaeological research area, regardless of whether that object is described from the perspective of archaeology, built heritage, landscape or movable heritage. The data on those objects is published in the CHO-KENNIS dataset, part of the Linked Data Voorziening (LDV) of the RCE. 

The structure and meaning of that data are determined by the Cultureel Erfgoed Ontologie (Cultural Heritage Ontology), abbreviated CEO. This ontology describes which kinds of objects are distinguished, such as Monument, Event (Gebeurtenis) and Complex, and which properties and relationships are possible. Examples are a monument number, a function, a dating or a relationship with a municipality. 

Technically, the dataset consists of millions of connected facts, called triples. Each triple has a subject, a relationship and a value or another object. Together, these triples form a knowledge graph. SPARQL is the query language used to query that graph, comparable to the role of SQL for tabular databases. 

### 7. How it works, step by step 

1. A user asks an AI client a question in plain language, for example: “Hoeveel rijksmonumenten staan er in Gouda zonder energielabel?” (How many rijksmonumenten are there in Gouda without an energy label?) 

2. The AI chooses a suitable tool and fills in the required parameters. 

3. Depending on the tool, the connector builds the technical search query or executes a SPARQL query that has been supplied. 

4. The connector sends the search query to the available RCE server or, when the question calls for it, to another linked source. 

5. The source processes the search query and sends the result back. 

6. The connector passes the result on to the AI client, which can turn it into a readable answer, a table, a report or a map. 

The connector does not keep a separate local copy of the complete source data. A question is put directly to the available source. The answer therefore reflects the state of that source at the moment of querying, taking into account the availability and updating of the source itself. 

### 8. The tools of the RCE CHO connector 

The RCE CHO connector currently offers 32 actions. The NL-GOV and Kadaster connectors have a comparable set, geared to their own sources. Each tool is a fixed building block for a specific task. The tools of the RCE CHO connector fall into five groups. 

#### A. Exploring the data and ontology 

These tools help establish which object types, properties, relationships and subsets are available before a concrete data question is run. 

- **Ontology search:** looks up a class or property by name or keyword. 

- **Ontology describe class and Ontology describe property:** describe how a class or property is defined in the data model. 

- **Ontology statistics:** gives an overview of the number of classes and properties in the ontology. 

- **Explore class:** investigates which relationships start from a class and where they lead. 

- **Explore incoming:** investigates from which classes, and via which relationships, instances of a class or resource are referred to. 

- **Graphs list:** shows the named graphs into which the data is divided. 

- **Verwijzingen:** gives the links to the Linked Data Voorziening of the RCE (the website and the SPARQL endpoints per dataset) and to the CEO ontology, so that the origin of an answer can be traced. 

- **Dataset statistics, Class instance counts and Property usage counts:** give counts of objects, types and properties in use. 

- **Describe resource uri:** shows the available data of one specific resource. 

#### B. Asking the data questions 

These tools run search queries on the available database. 

- **Query sparql:** runs a SPARQL query and returns the result in a readable form. If the query refers to a graph of one of the separate datasets (image library, library, maritime or municipal history), the connector itself routes it to the correct endpoint. 

- **Query sparql json:** runs the same kind of query and delivers technical JSON output for further processing. 

- **Query sparql geojson:** delivers geographic results in GeoJSON, so that they can be shown on a map. 

- **Query sparql mass:** queries a separate dataset on maritime heritage (shipwrecks), with its own query structure that does not coincide with the regular RCE CHO data. 

- **Query sparql afbeeldingen:** queries the separate dataset of the RCE image library (photographs, architectural drawings and prints), including creator, date, licence and the link with rijksmonumenten. 

- **Query sparql bibliotheek:** queries the separate library catalogue of the RCE (books and journal articles), with subjects, places and references to rijksmonumenten. 

- **Query sparql gemeentegeschiedenis:** queries the official municipal history of the Netherlands from 1812: when a municipality was created or abolished, what it was merged into, and how the municipal boundary ran at a given moment. 

#### C. Recognising and translating concepts 

These tools support the link between users' words, official concepts and URIs. That is needed when registrations use different labels, abbreviations or identifiers. 

- **Resolve concept label:** translates a label into the official concept entry within a chosen subset. 

- **Lookup termennetwerk uri and Zoek concept termennetwerk:** search for concepts and URIs in the national Termennetwerk. 

- **Semantics describe topic and Semantics list topics:** explain how to interpret parts of the dataset, such as objects that occur twice or the meaning of datings. 

#### D. Quality and query reliability 

These tools reduce the chance of search queries that look technically valid but, because of known model or query errors, produce an empty, incomplete or misleading result. 

- **Validate query and Validate query structured:** check a search query in advance for known pitfalls and common mistakes. 

- **Convert rd to wgs84:** converts Dutch Rijksdriehoek coordinates to WGS84 coordinates for map use. 

- **Ping:** checks whether the connection to the connector is available. 

#### E. Municipalities, area and cadastre 

These tools bundle a frequently requested combination of steps (unambiguously recognising a municipality, choosing the right data collection, applying a common filter) into one reliable call, so that they do not have to be built up separately, and in an error-prone way, each time. 

- **Resolve gemeente:** unambiguously recognises a municipality name, even when a province or historical municipality with the same name could cause confusion. It also reports whether a municipality was abolished through a municipal merger, which municipality it was merged into and which predecessors a municipality has. 

- **Monumenten in gemeente:** counts and shows rijksmonumenten in a chosen municipality, including the legal status. Also works for archaeological objects within that municipality, such as archaeological research areas and find locations. Because the municipality link in the source data has not been fully updated after municipal mergers, this tool by default also counts the abolished predecessors of a municipality and shows the breakdown. 

- **Grootste monumenten oppervlakte:** calculates and ranks monuments by area, directly from the available geometry. 

- **Percelen via spatial join:** determines which cadastral parcels a rijksmonument actually overlaps, independently of the RCE's own cadastre link, which is not always complete. 

### 9. Reliability as a design principle 

Reliability starts with the quality and structure of the source data. In addition, the connector offers tools with which search queries can be checked for known technical and semantic pitfalls. A query that gives no error message but silently returns nothing or something wrong is precisely the risk (a silent failure). 

The validate tools can therefore carry out an explicit check step before a search query is run. It is up to the AI client to actually call that step; the connector does not enforce this by default. This validation reduces the chance of known errors. It does not guarantee that every answer is substantively correct or complete and does not replace an assessment of the question asked, the source data and the outcome. 

Other points for attention remain, such as incomplete source data, differences between registrations, unexpected modelling or a technically correct query that does not perform exactly the intended selection. The connector makes such analyses faster and easier to verify, but does not remove the responsibility for interpretation. 

### 10. Management and prerequisites 

Management, responsibilities and prerequisites had not yet been defined at the time of writing; this process is planned for the autumn of 2026. For colleagues and management, these are logical questions that this section will answer at that time: 

- Who maintains the connector? 

- Who maintains the tools? 

- Who assesses changes? 

- Which availability is aimed for? 

- What happens when a source changes? 

- Which results may be used as decision information? 

- Are questions or results logged? 

- Are there privacy or security risks? 

The source code is publicly viewable on GitHub, but its precise terms have not yet been worked out. Once these agreements have been established, the following will in any case be included here: 

- the repository; 

- the licence; 

- the owner or maintainer; 

- the status: prototype, pilot or production; 

- the way to contribute; 

- the version control. 

_This note describes the connector in broad terms. The document explains what the connector does and why that approach is relevant. It is not a technical manual or a formal description of management arrangements._ 

### Appendix A. Practical examples 

The practical examples are included here as an appendix to keep the main text compact. For each example it states: what it is, which sources are combined, why it is relevant, and a link to the full version. 

##### **1. Building-area map** 

**What it is:** A single static HTML file with which you can search by address or by rijksmonument number and jump directly to the corresponding building. 

**Sources:** the BAG geometry (for the footprint area of a building), the rijksmonumenten register (to see whether a building is a rijksmonument, with a link to the register) and EP-Online (for a shortcut to the energy label). 

**Why it is relevant:** one place to check the area, monument status and energy label of a building, without having to search multiple systems. 

**Link:** <u>https://jolietjakeblues.github.io/footprint/</u> 

##### **2. Energy label monitor** 

**What it is:** a monitor that links energy labels to buildings. 

**Sources:** EP-Online (energy labels) and the BAG (accommodation object IDs). 

**Why it is relevant:** immediately shows which buildings have an outdated or missing label, per municipality or neighbourhood; relevant for sustainability tasks and for signalling where data quality in the basic registrations falls short. 

**Link:** <u>https://jolietjakeblues.github.io/energielabel/</u> 

_Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/67d505f1-2900-4bfe-b8dd-074b25c45a9f</u> 

##### **3. Archaeology monitor South Holland** 

**What it is:** a monitor of archaeological values and expectations in South Holland. 

**Sources:** archaeological value and expectation maps and data on spatial developments in the province (specific source citation to follow once established). 

**Why it is relevant:** makes visible early in planning processes where archaeological research or protection is needed, before a project gets stuck on finds in the ground. 

**Link:** <u>https://jolietjakeblues.github.io/ArcheologieMonitorZuid-Holland/</u> _Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/8a27e3e0-d5bd-4892-80ee-b6bc9cbc4b12</u> 

##### **4. Nitrogen, farms Gelderland, Natura 2000** 

**What it is:** a monitor of working monumental farms in Gelderland. 

**Sources:** CHO (monumental farms) and the boundaries of Natura 2000 areas. 

**Why it is relevant:** shows which farms lie at a short distance from protected nature areas; relevant for the nitrogen dossier and the relationship between agricultural activity and nature protection. 

**Link:** <u>https://jolietjakeblues.github.io/StkstofGelderland/</u> 

_Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/c6e34093-dbf7-4464-a493-90c1b5af3d96</u> 

##### **5. Densification monitor Dordrecht** 

**What it is:** a monitor of building activity within the protected townscapes of Dordrecht. 

**Sources:** CHO (protected townscapes) and data on building activity within that area (specific source citation to follow once established). 

**Why it is relevant:** shows where building, renovation or demolition is taking place within protected areas; important to safeguard the balance between the densification task and heritage protection and to signal tension in good time. 

**Link:** <u>https://jolietjakeblues.github.io/StadsgezichtenDordrecht/</u> _Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/4432c591-a8a1-47ca-ad71-2131fac194c2</u> 

##### **6. Groundwater monitor Gouda** 

**What it is:** a monitor of groundwater levels in the historic city centre of Gouda, now in two versions: a first version and a further developed version 2 with improved display and additional measurements. 

**Sources:** groundwater measurement data and data on soil type and subsoil of the historic city centre. 

**Why it is relevant:** fluctuating groundwater levels threaten the foundations of monumental buildings on wooden piles; water that is too low means pile rot. Early signalling makes timely measures possible. 

##### **Version 1** 

**Link:** <u>https://jolietjakeblues.github.io/GrondwaterGouda_1/</u> 

_Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/82b3493b-636f-4dce-b815-581d60694bd1</u> 

##### **Version 2 (further developed)** 

**Link:** <u>https://jolietjakeblues.github.io/GrondwaterGouda_2/</u> 

_Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/f3547312-0d4b-4a0b-ad81-66d96fee5d0</u> 

##### **7. Stacking of public-law restrictions on rijksmonument parcels** 

**What it is:** an analysis of rijksmonument parcels that, besides the heritage restriction, also carry other statutory restrictions. 

**Sources:** CHO (rijksmonument parcels) and the BRK-PB (public-law restriction registrations, such as soil remediation or nature protection), brought together via the Kadaster Kennisgraaf. 

**Why it is relevant:** of the 88,621 parcels with a monument restriction, 18.5% have at least one other restriction. The cluster of soil and nature restrictions (together almost 5,000 parcels) stands out in particular; a possible explanation is that this is related to industrial heritage with a history of contamination. These parcels do not fall in isolation under the heritage regime but under several laws at once, which means that permit and enforcement processes quickly involve multiple counters. 

**Reference date and source:** 6 July 2026; RCE CHO SPARQL endpoint combined with the Kadaster Kennisgraaf (KKG). 

**Link:** <u>https://jolietjakeblues.github.io/Stapeling-van-publiekrechtelijke-beperkingen-oprijksmonumentpercelen/</u> 

##### **8. Industrial monuments and soil restrictions** 

**What it is:** a follow-up analysis to example 7, which investigates whether rijksmonumenten with a soil-related public-law restriction more often have an industrial function than rijksmonumenten in general. 

**Sources:** the RCE CHO SPARQL endpoint (function name and legal status) and the soil subset from the stacking analysis of 6 July 2026 (example 7), which in turn runs on the Kadaster Kennisgraaf. 

**Why it is relevant:** of the 2,436 rijksmonumenten with a soil-related restriction, 9.1% to 16.1% have an industrial function, depending on a narrow or broader delimitation of ‘industrial’. For all 63,097 rijksmonumenten with a registered function name, this is 3.6% to 11.0%. This means that industrial functions occur clearly more often in this group than on average: an over-representation by a factor of 2.5 and 1.5 respectively, in both cases statistically significant (tested with a two-proportion z-test). The delimitation of ‘industrial’ is a classification of our own, not an official RCE typology, and it concerns a correlation, not a demonstrated cause: the restriction may be attached to the location, not to the building itself. **Reference date and source:** July 2026; RCE CHO SPARQL endpoint, follow-up to the stacking analysis of 6 July 2026. **Link:** <u>https://jolietjakeblues.github.io/Bodembeperkingen/</u> 

_Development version (Claude artifact):_ <u>https://claude.ai/public/artifacts/44999b6b-5aee-4bb8-b4bf-485eab2300f7</u> 
