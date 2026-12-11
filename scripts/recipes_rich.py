# Uitgebreide receptteksten voor Bonuspot. Eigen teksten, in de opbouw van een kookboekrecept.
# pan: [naam, hoeveelheid per volwassene, eenheid]  (eenheid None = naar smaak)
R = {}
def add(name, intro, pan, steps, tip):
    R[name] = {"intro": intro, "pan": pan, "steps": steps, "tip": tip}

add("Gewokte kipdij met paprika en rijst", "Snel doordeweeks wokgerecht: sappige kipdij met knapperige paprika in een zoet-zoute saus.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["gember", 1, "cm"], ["sojasaus", 1.5, "el"], ["honing", .5, "el"], ["zonnebloemolie", 1, "el"]],
 ["Kook de rijst volgens de aanwijzingen op de verpakking. Laat na het koken 5 minuten met de deksel op de pan staan.",
  "Snijd de kipdij in reepjes van ongeveer 1 cm. Snijd de paprika in reepjes en de ui in halve ringen. Snipper de knoflook en rasp de gember.",
  "Meng sojasaus en honing met 1 el water tot een sausje.",
  "Verhit de olie in een wok of grote koekenpan op hoog vuur. Bak de kip in 5 minuten rondom bruin en gaar. Haal uit de pan.",
  "Wok de ui en paprika 3 minuten. Voeg knoflook en gember toe en bak 1 minuut mee.",
  "Doe de kip terug in de wok, schenk het sausje erbij en laat 1 minuut indikken. Serveer met de rijst."],
 "Strooi er wat geroosterde sesamzaadjes of fijngesneden lente-ui over voor extra crunch.")

add("Tagliatelle met spinazie en feta", "Een romige vegetarische pasta in een kwartier, met citroen voor frisheid.",
 [["knoflook", 1, "teen"], ["olijfolie", 1, "el"], ["citroen", .25, "stuk"], ["peper", None, None]],
 ["Breng een grote pan water met een flinke snuf zout aan de kook.",
  "Snipper de knoflook. Rasp de gele schil van de citroen en pers het sap uit.",
  "Kook de verse tagliatelle in 2–3 minuten beetgaar. Bewaar een kopje kookvocht en giet af.",
  "Verhit de olie in dezelfde pan en fruit de knoflook 1 minuut. Voeg de spinazie in delen toe en laat slinken.",
  "Schep de pasta erdoor met een scheut kookvocht, het citroensap en de rasp. Verkruimel de feta erover en breng op smaak met peper."],
 "Een handje geroosterde pijnboompitten of walnoten maakt het gerecht nog lekkerder.")

add("Boerenkoolstamppot met rookworst", "Hollandse winterklassieker: smeuïge stamppot met een royale rookworst.",
 [["melk", 50, "ml"], ["boter", 10, "g"], ["mosterd", .5, "el"], ["nootmuskaat", None, None]],
 ["Schil de aardappelen en snijd ze in gelijke stukken. Zet ze net onder water met wat zout en breng aan de kook.",
  "Leg na 10 minuten de boerenkool op de aardappelen, doe de deksel op de pan en kook nog 10 minuten tot alles gaar is.",
  "Verwarm intussen de rookworst 10 minuten in een pan met heet, niet kokend water.",
  "Verwarm de melk. Giet de aardappelen en boerenkool af en stamp ze met boter en melk tot een smeuïge stamppot.",
  "Breng op smaak met mosterd, nootmuskaat, peper en zout. Snijd de rookworst in plakken en serveer erbij."],
 "Bak een paar spekjes uit en schep ze door de stamppot, of maak een kuiltje voor wat jus.")

add("Zalm uit de oven met broccoli en krieltjes", "Alles op één bakplaat: krokante krieltjes, zachte zalm en geroosterde broccoli.",
 [["olijfolie", 1.5, "el"], ["citroen", .25, "stuk"], ["knoflook", .5, "teen"], ["dille", None, None]],
 ["Verwarm de oven voor op 200 °C. Bekleed een bakplaat met bakpapier.",
  "Halveer de krieltjes en meng ze met 1 el olie, peper en zout. Rooster 15 minuten in de oven.",
  "Snijd de broccoli in roosjes. Meng met de rest van de olie en de geperste knoflook.",
  "Leg de broccoli en de zalm tussen de krieltjes. Bestrooi de zalm met peper, zout en wat citroenrasp.",
  "Bak nog 12–15 minuten tot de zalm net gaar is: hij moet nog licht glazig zijn in het midden.",
  "Knijp het citroensap erover en bestrooi met dille."],
 "Lekker met een lepel yoghurt of zure room gemengd met citroenrasp.")

add("Gehaktballetjes in tomatensaus met tagliatelle", "Kleine balletjes in een zachte tomatensaus: favoriet bij kinderen.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["paneermeel", 10, "g"], ["oregano", .5, "tl"], ["olijfolie", 1, "el"], ["Parmezaanse kaas", 10, "g"]],
 ["Meng het gehakt met paneermeel, de helft van de oregano, peper en zout. Draai er kleine balletjes van, ongeveer 6 per persoon.",
  "Snipper de ui en de knoflook.",
  "Verhit de olie in een hapjespan en bak de balletjes in 6–8 minuten rondom bruin. Haal ze uit de pan.",
  "Fruit ui en knoflook 3 minuten in het bakvet. Voeg de gezeefde tomaten en de rest van de oregano toe en breng aan de kook.",
  "Leg de balletjes in de saus en laat 10 minuten zachtjes pruttelen met de deksel op de pan.",
  "Kook intussen de pasta. Serveer de balletjes en saus op de pasta en rasp er Parmezaanse kaas over."],
 "Laat de saus langer pruttelen voor meer smaak, of roer er een handje spinazie door.")

add("Prei-gehaktschotel met puree", "Hartige ovenschotel met prei en gehakt onder een goudbruine laag puree.",
 [["boter", 15, "g"], ["melk", 50, "ml"], ["nootmuskaat", None, None], ["kerriepoeder", .5, "tl"], ["geraspte kaas", 20, "g"]],
 ["Verwarm de oven voor op 200 °C.",
  "Schil de aardappelen, kook ze in 20 minuten gaar en stamp ze met boter, warme melk, nootmuskaat, peper en zout tot puree.",
  "Snijd de prei in dunne ringen en was ze goed.",
  "Rul het gehakt in een koekenpan met de kerriepoeder. Voeg de prei toe en bak 5 minuten mee tot hij zacht is. Breng op smaak.",
  "Schep het gehaktmengsel in een ingevette ovenschaal. Verdeel de puree erover en strooi de kaas erop.",
  "Bak 20 minuten in de oven tot de bovenkant goudbruin is."],
 "Maak met een vork ribbels in de puree: dan wordt de bovenkant extra krokant.")

add("Tofu-curry met spinazie", "Romige Thaise curry met krokante tofu. Pittig of mild, zoals jij het lekker vindt.",
 [["rode currypasta", 1, "el"], ["ui", .5, "stuk"], ["limoen", .25, "stuk"], ["sojasaus", .5, "el"], ["zonnebloemolie", 1, "el"]],
 ["Kook de rijst volgens de aanwijzingen op de verpakking.",
  "Dep de tofu droog met keukenpapier en snijd in blokjes. Snipper de ui.",
  "Verhit de olie in een wok en bak de tofu in 6–8 minuten rondom goudbruin. Haal uit de pan.",
  "Fruit de ui 2 minuten. Bak de currypasta 1 minuut mee tot hij gaat geuren.",
  "Schenk de kokosmelk erbij, breng aan de kook en laat 5 minuten zachtjes koken.",
  "Doe de tofu terug, laat de spinazie erin slinken en breng op smaak met sojasaus en limoensap. Serveer met de rijst."],
 "Gebruik voor kinderen maar een halve lepel currypasta en zet sambal apart op tafel.")

add("Kabeljauw met prei en puree", "Zachte witvis op een bedje van gestoofde prei met romige puree.",
 [["boter", 20, "g"], ["melk", 50, "ml"], ["mosterd", .5, "el"], ["citroen", .25, "stuk"], ["bloem", 5, "g"]],
 ["Schil de aardappelen, kook ze in 20 minuten gaar en stamp tot puree met de helft van de boter, warme melk, peper en zout.",
  "Snijd de prei in ringen en was goed. Smoor de prei in 10 g boter met de deksel op de pan in 8 minuten zacht. Roer de mosterd erdoor.",
  "Dep de kabeljauw droog, bestrooi met peper en zout en haal hem door een beetje bloem.",
  "Bak de vis in de rest van de boter 3–4 minuten per kant tot hij net gaar is.",
  "Serveer de vis op de prei met de puree en een partje citroen."],
 "Vis is gaar als het vlees in lagen uit elkaar valt. Te lang bakken maakt hem droog.")

add("Kikkererwtencurry met broccoli", "Voedzame vega curry, mild gekruid en klaar in 25 minuten.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["kerriepoeder", 1, "tl"], ["gember", 1, "cm"], ["zonnebloemolie", 1, "el"]],
 ["Kook de rijst. Snipper de ui en knoflook en rasp de gember. Spoel de kikkererwten af.",
  "Verhit de olie en fruit ui, knoflook en gember 3 minuten. Bak de kerriepoeder 1 minuut mee.",
  "Voeg de kikkererwten en kokosmelk toe en laat 10 minuten zachtjes koken.",
  "Snijd de broccoli in kleine roosjes en kook ze de laatste 4 minuten mee.",
  "Breng op smaak met peper en zout en serveer met de rijst."],
 "Lekker met een lepel yoghurt en wat verse koriander erover.")

add("Airfryerkip met krieltjes en broccoli", "Krokante kip en goudbruine krieltjes uit de airfryer, met weinig afwas.",
 [["olijfolie", 1, "el"], ["paprikapoeder", 1, "tl"], ["knoflookpoeder", .5, "tl"], ["mayonaise", 1, "el"]],
 ["Halveer de krieltjes en meng met de helft van de olie, de helft van de paprikapoeder, peper en zout.",
  "Wrijf de kip in met de rest van de olie, paprikapoeder, knoflookpoeder, peper en zout.",
  "Bak de krieltjes 10 minuten op 200 °C in de airfryer.",
  "Leg de kip erbij en bak nog 15 minuten. Schud halverwege de mand.",
  "Kook of stoom intussen de broccoliroosjes in 5 minuten beetgaar.",
  "Serveer met een klodder mayonaise of een frisse dip."],
 "Controleer of de kip gaar is: het vocht moet helder zijn als je erin prikt.")

add("Romige champignonrisotto", "Klassieke risotto met gebakken champignons en Parmezaanse kaas.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["bouillon", 250, "ml"], ["boter", 15, "g"], ["Parmezaanse kaas", 20, "g"], ["olijfolie", 1, "el"]],
 ["Los het bouillontablet op in heet water en houd warm.",
  "Snijd de champignons in plakjes en bak ze in de olie op hoog vuur bruin. Breng op smaak en zet apart.",
  "Snipper ui en knoflook en fruit ze in de helft van de boter 3 minuten.",
  "Voeg de risottorijst toe en bak 1 minuut tot de korrels glazig worden.",
  "Voeg steeds een scheut bouillon toe en roer tot die is opgenomen. Herhaal 18–20 minuten tot de rijst romig en beetgaar is.",
  "Roer de champignons, de rest van de boter en de geraspte Parmezaanse kaas erdoor. Laat 2 minuten rusten."],
 "Een scheutje witte wijn na het aanbakken van de rijst geeft extra diepte.")

add("Shakshuka met paprika en feta", "Eieren gepocheerd in een kruidige tomaten-paprikasaus, uit één pan.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["komijn", .5, "tl"], ["paprikapoeder", .5, "tl"], ["olijfolie", 1, "el"], ["brood", 2, "snee"]],
 ["Snijd de paprika in reepjes en de ui in halve ringen. Snipper de knoflook.",
  "Verhit de olie in een koekenpan met deksel. Bak ui en paprika 8 minuten zacht.",
  "Bak knoflook, komijn en paprikapoeder 1 minuut mee. Voeg de gezeefde tomaten toe en laat 5 minuten inkoken.",
  "Maak met een lepel kuiltjes en breek in elk kuiltje een ei.",
  "Doe de deksel op de pan en laat 6–8 minuten zachtjes garen tot het eiwit gestold is.",
  "Verkruimel de feta erover en serveer met brood om de saus op te deppen."],
 "Houd de dooiers vloeibaar voor de lekkerste shakshuka. Haal de pan op tijd van het vuur.")

add("Wraps met gehakt en paprika", "Tex-Mex op tafel: zelf je wrap vullen met kruidig gehakt.",
 [["ui", .5, "stuk"], ["tacokruiden", 1, "tl"], ["zure room", 30, "ml"], ["geraspte kaas", 25, "g"], ["zonnebloemolie", .5, "el"]],
 ["Snijd de paprika in reepjes en snipper de ui.",
  "Verhit de olie en rul het gehakt in 5 minuten bruin.",
  "Voeg ui en paprika toe en bak 4 minuten mee. Roer de tacokruiden en een scheut water erdoor en laat 2 minuten indikken.",
  "Verwarm de wraps 20 seconden per kant in een droge koekenpan.",
  "Zet alles op tafel: wraps, gehakt, zure room en geraspte kaas. Ieder vult zijn eigen wrap."],
 "Maak er een bakje rauwkost bij, zoals komkommer, sla of maïs.")

add("Romige zalmpasta met spinazie", "Romige pasta met zalm en spinazie, binnen 20 minuten klaar.",
 [["knoflook", 1, "teen"], ["kookroom", 60, "ml"], ["citroen", .25, "stuk"], ["olijfolie", 1, "el"], ["peper", None, None]],
 ["Kook de pasta. Bewaar een kopje kookvocht.",
  "Snijd de zalm in blokjes en snipper de knoflook.",
  "Verhit de olie en bak de zalm 2–3 minuten. Haal uit de pan.",
  "Fruit de knoflook 1 minuut, schenk de kookroom erbij en laat de spinazie erin slinken.",
  "Schep de pasta, zalm en een scheut kookvocht erdoor. Breng op smaak met citroensap, peper en zout."],
 "Gerookte zalm kan ook: schep die er pas op het laatst door.")

add("Yoghurt met banaan en granola", "Snel ontbijt met crunch en fruit.",
 [["honing", 1, "tl"], ["kaneel", None, None]],
 ["Schep de yoghurt in kommen.", "Snijd de banaan in plakjes en verdeel over de yoghurt.",
  "Strooi de granola erover.", "Druppel er eventueel wat honing over en bestrooi met kaneel."],
 "Leg er in het weekend wat bevroren rood fruit bij.")

add("Havermout met appel en kaneel", "Warm en vullend ontbijt voor koude ochtenden.",
 [["kaneel", .5, "tl"], ["honing", 1, "tl"], ["rozijnen", 10, "g"]],
 ["Breng de havermout met de melk en een snufje zout aan de kook.", "Laat 3–4 minuten zachtjes koken en roer regelmatig.",
  "Rasp of snijd de appel in blokjes en roer met de rozijnen door de pap.", "Bestrooi met kaneel en druppel er wat honing over."],
 "Maak het in de magnetron: 2 minuten op vol vermogen, halverwege roeren.")

add("Volkorenbrood met kaas en komkommer", "Klassiek en snel klaar.",
 [["boter", 5, "g"]],
 ["Besmeer het brood dun met boter.", "Beleg met kaas.", "Snijd de komkommer in dunne plakjes en leg erop. Bestrooi eventueel met peper."],
 "Voeg wat tuinkers of radijs toe voor meer groente.")

add("Roerei op toast met tomaat", "Romig roerei op knapperig brood.",
 [["boter", 5, "g"], ["melk", 1, "el"], ["bieslook", None, None]],
 ["Klop de eieren los met melk, peper en zout.", "Rooster het brood.",
  "Smelt de boter op laag vuur en giet de eieren erin. Roer langzaam met een spatel tot ze net gestold zijn.",
  "Leg het roerei op de toast met plakjes tomaat en bestrooi met bieslook."],
 "Haal de pan van het vuur als het ei nog net nat is: het wordt vanzelf gaar.")

add("Brood met pindakaas en banaan", "Zoet en vullend ontbijt.", [],
 ["Rooster het brood als je dat lekker vindt.", "Besmeer met pindakaas.", "Leg er plakjes banaan op."],
 "Lekker met een snufje kaneel erover.")

add("Kleine pannenkoekjes met appel", "Poffertjesachtige pannenkoekjes met stukjes appel.",
 [["bloem", 40, "g"], ["boter", 10, "g"], ["suiker", 5, "g"], ["kaneel", .25, "tl"]],
 ["Meng bloem, suiker, kaneel en een snufje zout. Klop er de eieren en de melk door tot een glad beslag.",
  "Schil de appel en rasp hem grof. Roer door het beslag.",
  "Smelt wat boter in een koekenpan op middelhoog vuur.",
  "Schep kleine hoopjes beslag in de pan en bak ze 1–2 minuten per kant goudbruin."],
 "Lekker met een beetje poedersuiker of stroop.")

add("Tosti ham-kaas met tomaat", "Een tosti met een frisse twist.",
 [["boter", 5, "g"], ["mosterd", .5, "tl"]],
 ["Besmeer 1 snee brood dun met mosterd.", "Beleg met kaas, ham, plakjes tomaat en nog wat kaas. Leg de tweede snee erop.",
  "Besmeer de buitenkant dun met boter.", "Bak in een tosti-ijzer of koekenpan tot goudbruin en de kaas gesmolten is, ongeveer 3 minuten per kant."],
 "Druk de tosti in de pan aan met een spatel voor een knapperige korst.")

add("Tomatensoep met brood", "Warme tomatensoep, extra lekker gemaakt.",
 [["peterselie", None, None], ["kookroom", 20, "ml"], ["olijfolie", .5, "el"]],
 ["Verwarm de soep in een pan.", "Roer er een scheutje kookroom door.", "Rooster het brood met een beetje olijfolie.",
  "Bestrooi de soep met peterselie en serveer met het brood."],
 "Doe er een handje gekookte pasta of balletjes in voor een maaltijdsoep.")

add("Omelet met paprika en kaas", "Een stevige omelet vol groente.",
 [["boter", 10, "g"], ["bieslook", None, None]],
 ["Snijd de paprika in kleine blokjes.", "Klop de eieren los met peper en zout.",
  "Bak de paprika 3 minuten in de boter.", "Giet de eieren erover, strooi de kaas erop en laat op laag vuur met de deksel op de pan stollen, ongeveer 4 minuten.",
  "Vouw dubbel en bestrooi met bieslook."],
 "Ook lekker met restjes groente van gisteren.")

add("Wrap met hummus en rauwkost", "Frisse lunchwrap met zelfgemaakte hummus.",
 [["citroen", .25, "stuk"], ["tahin", .5, "el"], ["olijfolie", .5, "el"], ["komijn", .25, "tl"], ["knoflook", .5, "teen"]],
 ["Spoel de kikkererwten af.", "Pureer ze met citroensap, tahin, olie, komijn, knoflook en een scheut water tot een gladde hummus. Breng op smaak.",
  "Snijd komkommer en tomaat in reepjes.", "Besmeer de wraps met hummus, beleg met rauwkost en rol strak op."],
 "Over hummus bewaar je 3 dagen in de koelkast.")

add("Pastasalade met feta en tomaat", "Pastasalade die je ook goed mee kunt nemen.",
 [["olijfolie", 1, "el"], ["citroen", .25, "stuk"], ["oregano", .25, "tl"], ["rode ui", .25, "stuk"]],
 ["Kook de pasta, spoel af met koud water en laat uitlekken.", "Snijd tomaat en komkommer in blokjes en de rode ui in dunne ringen.",
  "Maak een dressing van olie, citroensap, oregano, peper en zout.", "Meng alles en verkruimel de feta erover."],
 "Maak hem 's ochtends: na een paar uur in de koelkast smaakt hij nog beter.")

add("Broodje ei met komkommer", "Klassieke eiersalade op brood.",
 [["mayonaise", 1, "el"], ["bieslook", None, None]],
 ["Kook de eieren 8 minuten. Laat schrikken onder koud water en pel ze.", "Prak ze met mayonaise, peper, zout en bieslook.",
  "Beleg het brood met de eiersalade en plakjes komkommer."],
 "Een snufje kerriepoeder door de eiersalade is ook lekker.")

add("Pasta pesto met courgette en kip", "Groene pasta met gebakken courgette en kip.",
 [["groene pesto", 1.5, "el"], ["Parmezaanse kaas", 15, "g"], ["olijfolie", 1, "el"], ["knoflook", .5, "teen"]],
 ["Kook de pasta. Bewaar een kopje kookvocht.", "Snijd de kip in blokjes en de courgette in halve maantjes.",
  "Bak de kip in de olie in 5 minuten goudbruin en gaar. Breng op smaak.", "Bak de courgette en knoflook 4 minuten mee.",
  "Schep pasta, pesto en een scheut kookvocht erdoor. Bestrooi met Parmezaanse kaas."],
 "Voeg een handje cherrytomaatjes toe voor kleur.")

add("Kip tikka met bloemkool en rijst", "Kruidige Indiase kip in romige yoghurtsaus.",
 [["tikka masala kruiden", 1.5, "tl"], ["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["gember", 1, "cm"], ["tomatenpuree", .5, "el"], ["zonnebloemolie", 1, "el"]],
 ["Kook de rijst. Snijd de kip in blokjes en meng met de helft van de yoghurt en de kruiden. Laat even staan.",
  "Snipper ui en knoflook en rasp de gember. Snijd de bloemkool in kleine roosjes.",
  "Fruit ui, knoflook en gember 3 minuten in de olie. Bak de tomatenpuree 1 minuut mee.",
  "Voeg de kip toe en bak 5 minuten. Voeg de bloemkool en een scheut water toe en laat 10 minuten garen met de deksel op de pan.",
  "Roer de rest van de yoghurt erdoor, laat niet meer koken en serveer met de rijst."],
 "Gebruik voor kinderen de helft van de kruiden. Lekker met naanbrood.")

add("Chili sin carne", "Vullende vegetarische chili met bonen en maïs.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["chilikruiden", 1, "tl"], ["tomatenpuree", .5, "el"], ["zure room", 30, "ml"], ["olijfolie", 1, "el"]],
 ["Kook de rijst. Snipper ui en knoflook en snijd de paprika in blokjes.",
  "Fruit ui, knoflook en paprika 5 minuten in de olie. Bak de chilikruiden en tomatenpuree 1 minuut mee.",
  "Voeg de gezeefde tomaten, de afgespoelde bonen en de maïs toe.",
  "Laat 15 minuten zachtjes pruttelen tot de chili ingedikt is. Breng op smaak.",
  "Serveer met de rijst en een lepel zure room."],
 "De chili smaakt de dag erna nog beter en is goed in te vriezen.")

add("Chili con carne", "De klassieker met rundergehakt en kidneybonen.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["chilikruiden", 1, "tl"], ["tomatenpuree", .5, "el"], ["zure room", 30, "ml"], ["olijfolie", .5, "el"]],
 ["Kook de rijst. Snipper ui en knoflook.", "Rul het gehakt in de olie bruin. Bak ui en knoflook 3 minuten mee.",
  "Roer de chilikruiden en tomatenpuree erdoor en bak 1 minuut.", "Voeg de tomaten en afgespoelde bonen toe en laat 15–20 minuten zachtjes koken.",
  "Serveer met rijst en een lepel zure room."],
 "Een blokje pure chocolade door de chili geeft een diepe, ronde smaak.")

add("Nasi met kip en sperziebonen", "Zelfgemaakte nasi met een gebakken eitje erop.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["nasikruiden", 1, "tl"], ["ketjap", 1.5, "el"], ["zonnebloemolie", 1, "el"], ["sambal", None, None]],
 ["Kook de rijst, liefst een paar uur van tevoren, en laat afkoelen. Koude rijst bakt het mooist.",
  "Kook de sperziebonen 5 minuten en snijd in stukjes. Snijd de kip in reepjes en snipper ui en knoflook.",
  "Bak de kip in de olie gaar. Voeg ui, knoflook en nasikruiden toe en bak 3 minuten mee.",
  "Voeg de rijst en bonen toe en roerbak 5 minuten op hoog vuur. Breng op smaak met ketjap.",
  "Bak de eieren als spiegelei en leg er een op elk bord. Zet sambal apart op tafel."],
 "Lekker met kroepoek en atjar.")

add("Bami met spekjes en groente", "Snelle bami vol groente.",
 [["bamikruiden", 1, "tl"], ["ketjap", 1.5, "el"], ["knoflook", 1, "teen"], ["zonnebloemolie", 1, "el"]],
 ["Kook de mie volgens de verpakking, spoel kort af en laat uitlekken.", "Snijd de prei in ringen en de wortel in dunne reepjes. Snipper de knoflook.",
  "Bak de spekjes in een wok knapperig uit.", "Voeg knoflook, wortel en prei toe en roerbak 5 minuten met de bamikruiden.",
  "Schep de mie erdoor met de ketjap en roerbak nog 2 minuten tot alles heet is."],
 "Vervang de spekjes door kipreepjes of een omelet voor variatie.")

add("Hutspot met rookworst", "Echte Hollandse pot met wortel, ui en aardappel.",
 [["ui", .75, "stuk"], ["boter", 15, "g"], ["melk", 40, "ml"], ["nootmuskaat", None, None]],
 ["Schil de aardappelen en wortels en snijd in stukken. Snijd de uien in parten.",
  "Doe alles in een pan, zet net onder water met wat zout en kook in 20 minuten gaar.",
  "Verwarm de rookworst 10 minuten in heet water.",
  "Giet de groente af en stamp grof met boter en warme melk. Breng op smaak met nootmuskaat, peper en zout.",
  "Serveer met de rookworst in plakken."],
 "Hutspot is ook heerlijk met klapstuk of een gehaktbal.")

add("Rode kool met gehaktballen en aardappelen", "Ouderwets lekker: zoetzure rode kool met een stevige gehaktbal.",
 [["kruidnagel", .5, "stuk"], ["appelstroop", 1, "el"], ["boter", 20, "g"], ["paneermeel", 10, "g"], ["ei", .25, "stuk"], ["laurier", None, None]],
 ["Doe de rode kool met de kruidnagel, laurier, appelstroop en een scheut water in een pan en stoof 30 minuten zachtjes.",
  "Meng het gehakt met paneermeel, ei, peper en zout en draai er stevige ballen van.",
  "Bak de ballen rondom bruin in de boter. Zet het vuur laag en laat met de deksel op de pan 15 minuten garen. Draai af en toe om.",
  "Kook intussen de aardappelen gaar.",
  "Haal de kruidnagel uit de kool en serveer met aardappelen, gehaktballen en de jus uit de pan."],
 "Schep er een geraspte appel door voor extra frisheid.")

add("Witlof met ham en kaas uit de oven", "Witlofrolletjes met ham in een kaassaus uit de oven.",
 [["boter", 15, "g"], ["bloem", 15, "g"], ["melk", 150, "ml"], ["nootmuskaat", None, None]],
 ["Verwarm de oven voor op 200 °C. Kook de aardappelen gaar.",
  "Snijd een klein kegeltje uit de onderkant van de witlof tegen de bitterheid. Kook de struiken 5 minuten en laat goed uitlekken.",
  "Rol elke struik in een plak ham en leg in een ingevette ovenschaal.",
  "Smelt de boter, roer de bloem erdoor en voeg al roerend de melk toe tot een gladde saus. Smelt de helft van de kaas erin en breng op smaak met nootmuskaat.",
  "Giet de saus over de witlof, strooi de rest van de kaas erop en bak 25 minuten tot goudbruin.",
  "Serveer met de aardappelen of puree."],
 "Knijp de gekookte witlof voorzichtig uit, anders wordt de saus waterig.")

add("Zoete-aardappelcurry met linzen", "Romige, milde curry vol plantaardige eiwitten.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["kerriepoeder", 1, "tl"], ["gember", 1, "cm"], ["zonnebloemolie", 1, "el"], ["limoen", .25, "stuk"]],
 ["Schil de zoete aardappel en snijd in blokjes van 2 cm. Snipper ui en knoflook en rasp de gember.",
  "Fruit ui, knoflook en gember 3 minuten in de olie. Bak de kerriepoeder 1 minuut mee.",
  "Voeg zoete aardappel, gespoelde linzen, kokosmelk en 100 ml water per persoon toe.",
  "Laat 20 minuten zachtjes koken tot de linzen zacht zijn.",
  "Laat de spinazie erin slinken en breng op smaak met limoensap, peper en zout."],
 "Lekker met naan of rijst, en een schep yoghurt.")

add("Pizza met mozzarella en paprika", "Zelf pizza maken: leuk om samen te doen.",
 [["oregano", .5, "tl"], ["olijfolie", 1, "el"], ["knoflook", .5, "teen"], ["basilicum", None, None]],
 ["Verwarm de oven zo heet mogelijk voor, 225–250 °C. Leg het deeg uit op een bakplaat met bakpapier.",
  "Meng de gezeefde tomaten met geperste knoflook, oregano, peper en zout en besmeer het deeg ermee.",
  "Snijd de paprika in reepjes en scheur de mozzarella in stukjes. Verdeel over de pizza.",
  "Besprenkel met olijfolie en bak 12–15 minuten tot de rand goudbruin is.",
  "Leg er na het bakken wat basilicum op."],
 "Laat kinderen hun eigen stuk beleggen met hun favoriete groente.")

add("Roerbak met garnalen en mie", "Snelle Aziatische roerbak met garnalen.",
 [["sojasaus", 1.5, "el"], ["knoflook", 1, "teen"], ["gember", 1, "cm"], ["zonnebloemolie", 1, "el"], ["sesamzaad", 1, "tl"]],
 ["Kook de mie en de sperziebonen in 5 minuten gaar. Laat uitlekken.", "Snijd de paprika in reepjes. Snipper knoflook en rasp de gember.",
  "Verhit de olie in een wok op hoog vuur. Roerbak knoflook, gember en paprika 3 minuten.",
  "Voeg de garnalen toe en bak 2 minuten tot ze roze zijn.",
  "Schep mie en bonen erdoor met de sojasaus. Bestrooi met sesamzaad."],
 "Bak garnalen kort: dan blijven ze sappig.")

add("Ovenschotel met zoete aardappel en gehakt", "Kleurrijke ovenschotel met een zoete puree.",
 [["ui", .5, "stuk"], ["nootmuskaat", None, None], ["boter", 10, "g"], ["paprikapoeder", .5, "tl"]],
 ["Verwarm de oven voor op 200 °C.", "Schil de zoete aardappel, kook in 15 minuten gaar en stamp met boter tot puree. Breng op smaak met nootmuskaat.",
  "Rul het gehakt met de gesnipperde ui en paprikapoeder. Laat de spinazie erin slinken.",
  "Schep het gehakt in een ovenschaal, verdeel de puree erover en strooi de kaas erop.", "Bak 20 minuten tot goudbruin."],
 "Ook lekker met linzen in plaats van gehakt.")

add("Tonijnpasta met tomaat", "Pasta uit de voorraadkast in 20 minuten.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["kappertjes", 1, "tl"], ["olijfolie", 1, "el"], ["oregano", .25, "tl"]],
 ["Kook de pasta.", "Snipper ui en knoflook en fruit ze 3 minuten in de olie.",
  "Voeg de gezeefde tomaten en oregano toe en laat 5 minuten koken.", "Roer de uitgelekte tonijn en kappertjes erdoor en warm 2 minuten mee.",
  "Schep de pasta door de saus en breng op smaak."],
 "Een handje zwarte olijven maakt het nog mediterraner.")

add("Gevulde paprika's met gehakt en rijst", "Paprika's gevuld met kruidig gehakt en rijst uit de oven.",
 [["ui", .5, "stuk"], ["paprikapoeder", .5, "tl"], ["tomatenpuree", .5, "el"], ["olijfolie", .5, "el"]],
 ["Verwarm de oven voor op 200 °C en kook de rijst.", "Rul het gehakt met de gesnipperde ui. Roer paprikapoeder en tomatenpuree erdoor en meng met de rijst.",
  "Halveer de paprika's in de lengte en verwijder de zaadlijsten.", "Vul de helften, strooi de kaas erop en leg ze in een ovenschaal met een bodempje water.",
  "Bak 25–30 minuten tot de paprika zacht is."],
 "Lekker met een frisse yoghurtdip en een salade.")

add("Kip met courgette en krieltjes uit de oven", "Kip en groente van de bakplaat met Italiaanse kruiden.",
 [["olijfolie", 1.5, "el"], ["Italiaanse kruiden", 1, "tl"], ["knoflook", 1, "teen"], ["citroen", .25, "stuk"]],
 ["Verwarm de oven voor op 210 °C.", "Halveer de krieltjes en snijd courgette en kip in grove stukken.",
  "Meng alles met olie, kruiden, geperste knoflook, peper en zout op een bakplaat.", "Rooster 30 minuten en schep halverwege om.",
  "Knijp er citroensap over voor het serveren."],
 "Voeg cherrytomaatjes toe in de laatste 10 minuten.")

add("Bloemkool met kaassaus en gehaktballetjes", "Hollandse pot met romige kaassaus.",
 [["boter", 20, "g"], ["bloem", 15, "g"], ["melk", 150, "ml"], ["nootmuskaat", None, None], ["paneermeel", 10, "g"]],
 ["Kook de aardappelen en de bloemkoolroosjes gaar.", "Meng het gehakt met paneermeel, peper en zout en draai kleine balletjes. Bak ze in de helft van de boter rondom bruin en gaar.",
  "Smelt de rest van de boter, roer de bloem erdoor en voeg al roerend de melk toe tot een gladde saus.", "Smelt de kaas in de saus en breng op smaak met nootmuskaat.",
  "Giet de kaassaus over de bloemkool en serveer met aardappelen en balletjes."],
 "Zet de bloemkool met saus 10 minuten onder de grill voor een goudbruin korstje.")

add("Wraps met kip, avocado en maïs", "Frisse wraps met kruidige kip.",
 [["tacokruiden", 1, "tl"], ["zure room", 30, "ml"], ["limoen", .25, "stuk"], ["zonnebloemolie", .5, "el"]],
 ["Snijd de kip in reepjes en bak in de olie met de tacokruiden gaar.", "Prak de avocado met limoensap, peper en zout.",
  "Laat de maïs uitlekken.", "Verwarm de wraps kort in een droge pan.", "Vul met avocado, kip, maïs en een lepel zure room."],
 "Voeg geraspte kaas en sla toe voor een complete maaltijd.")

add("Spaghetti bolognese", "Rijke tomatensaus met gehakt die je best wat langer laat pruttelen.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["oregano", .5, "tl"], ["tomatenpuree", .5, "el"], ["olijfolie", 1, "el"], ["Parmezaanse kaas", 15, "g"]],
 ["Snipper ui en knoflook en rasp de wortel.", "Rul het gehakt in de olie bruin. Bak ui, knoflook en wortel 5 minuten mee.",
  "Bak de tomatenpuree 1 minuut mee. Voeg de gezeefde tomaten en oregano toe.",
  "Laat minimaal 20 minuten zachtjes pruttelen. Hoe langer, hoe lekkerder.", "Kook de spaghetti en serveer met de saus en geraspte Parmezaanse kaas."],
 "Maak een dubbele portie en vries de helft in voor een drukke avond.")

add("Risotto met spinazie en spekjes", "Romige risotto met hartige spekjes.",
 [["ui", .5, "stuk"], ["bouillon", 250, "ml"], ["Parmezaanse kaas", 20, "g"], ["boter", 10, "g"]],
 ["Los de bouillon op in heet water en houd warm.", "Bak de spekjes knapperig uit en zet apart.",
  "Fruit de gesnipperde ui in het spekvet. Bak de risottorijst 1 minuut mee.",
  "Voeg steeds een scheut bouillon toe en roer tot die is opgenomen, 18–20 minuten.",
  "Roer spinazie, spekjes, boter en Parmezaanse kaas erdoor tot alles romig is."],
 "Vervang de spekjes door champignons voor een vega versie.")

add("Pannenkoeken met spek", "Echte Hollandse pannenkoeken als avondeten.",
 [["bloem", 60, "g"], ["boter", 10, "g"], ["stroop", 1, "el"], ["poedersuiker", None, None]],
 ["Doe de bloem en een snufje zout in een kom. Maak een kuiltje en klop er de eieren en de helft van de melk door tot een glad beslag.",
  "Klop de rest van de melk erdoor en laat het beslag 10 minuten rusten.",
  "Bak een paar spekreepjes in een koekenpan met een klein beetje boter.",
  "Giet een dunne laag beslag over het spek en bak de pannenkoek op middelhoog vuur tot de bovenkant droog is. Draai om en bak 1 minuut.",
  "Serveer met stroop of poedersuiker."],
 "Maak ook een paar met appel of kaas, dan kiest iedereen zijn favoriet.")

add("Zalm teriyaki met rijst en broccoli", "Glanzende zalm in zoete Japanse saus.",
 [["teriyakisaus", 1.5, "el"], ["sesamzaad", 1, "tl"], ["zonnebloemolie", .5, "el"], ["lente-ui", .5, "stuk"]],
 ["Kook de rijst. Stoom de broccoliroosjes in 5 minuten beetgaar.", "Verhit de olie en bak de zalm met het vel naar beneden 4 minuten. Draai om en bak nog 2 minuten.",
  "Schenk de teriyakisaus erbij en laat 1 minuut inkoken. Schep de saus over de zalm.",
  "Serveer met rijst en broccoli. Bestrooi met sesamzaad en lente-ui in ringetjes."],
 "Rooster het sesamzaad kort in een droge pan voor meer smaak.")

add("Linzendahl met rijst", "Indiase linzenstoof: goedkoop, gezond en vol smaak.",
 [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["kerriepoeder", 1, "tl"], ["gember", 1, "cm"], ["zonnebloemolie", 1, "el"], ["citroen", .25, "stuk"]],
 ["Kook de rijst. Spoel de linzen af.", "Fruit ui, knoflook en gember 3 minuten in de olie. Bak de kerriepoeder 1 minuut mee.",
  "Voeg linzen, tomaten, kokosmelk en 100 ml water per persoon toe.", "Laat 20 minuten zachtjes koken tot de linzen uit elkaar vallen. Roer af en toe.",
  "Breng op smaak met citroensap, peper en zout en serveer met de rijst."],
 "Strooi er verse koriander over en serveer met naan.")

add("Kabeljauw met zoete-aardappelpuree en sperziebonen", "Lichte vismaaltijd met een zoete puree.",
 [["boter", 15, "g"], ["citroen", .25, "stuk"], ["bloem", 5, "g"]],
 ["Schil de zoete aardappel, kook in 15 minuten gaar en stamp met de helft van de boter tot puree.", "Kook de sperziebonen in 6 minuten beetgaar.",
  "Dep de vis droog, bestrooi met peper en zout en haal door wat bloem.", "Bak in de rest van de boter 3–4 minuten per kant.",
  "Serveer met puree, bonen en een partje citroen."],
 "Bestrooi de bonen met wat geroosterde amandelen.")

add("Mie goreng met ei en groente", "Indonesische gebakken mie, vega en snel.",
 [["ketjap", 1.5, "el"], ["knoflook", 1, "teen"], ["sambal", None, None], ["zonnebloemolie", 1, "el"], ["ui", .5, "stuk"]],
 ["Kook de mie en de sperziebonen.", "Snijd wortel in dunne reepjes en snipper ui en knoflook.",
  "Roerbak ui, knoflook en wortel 3 minuten in de olie.", "Voeg mie en bonen toe en roerbak 3 minuten met de ketjap.",
  "Bak de eieren als spiegelei en leg ze op de mie. Zet sambal apart voor wie dat lust."],
 "Bestrooi met gebakken uitjes voor de echte smaak.")

add("Kwark met mandarijn en granola", "Eiwitrijk ontbijt met frisse mandarijn.", [["honing", 1, "tl"]],
 ["Schep de kwark in kommen.", "Pel de mandarijnen en verdeel de partjes erover.", "Strooi de granola erop en druppel er wat honing over."],
 "Roer een beetje vanillesuiker door de kwark voor een dessertgevoel.")

add("Crackers met avocado en ei", "Snel en voedzaam.", [["citroen", .1, "stuk"], ["chilivlokken", None, None]],
 ["Kook de eieren 8 minuten en pel ze.", "Prak de avocado met citroensap, peper en zout.", "Besmeer de crackers en leg er plakjes ei op. Bestrooi met wat chilivlokken."],
 "Avocado verkleurt niet zo snel met een beetje citroensap.")

add("Brood met hagelslag", "Typisch Hollands ontbijt.", [["boter", 5, "g"]],
 ["Besmeer het brood met boter.", "Strooi er ruim hagelslag op en druk licht aan."],
 "Combineer met een stuk fruit voor een completer ontbijt.")

add("Overnight oats met banaan", "Maak je de avond van tevoren: 's ochtends direct klaar.", [["honing", 1, "tl"], ["kaneel", .25, "tl"], ["chiazaad", 5, "g"]],
 ["Meng havermout, chiazaad, kaneel en de melk in een potje of bakje.", "Zet een nacht afgedekt in de koelkast.",
  "Roer 's ochtends door en leg plakjes banaan erop. Druppel er wat honing over."],
 "Neem het potje mee naar je werk of school.")

add("Wentelteefjes", "Oud brood wordt een feestontbijt.", [["kaneel", .5, "tl"], ["suiker", 5, "g"], ["boter", 10, "g"]],
 ["Klop eieren, melk en kaneel los in een diep bord.", "Haal de sneetjes brood er aan beide kanten door.",
  "Bak ze in boter op middelhoog vuur 2 minuten per kant goudbruin.", "Bestrooi met suiker."],
 "Lekker met fruit of een beetje yoghurt.")

add("Yoghurt met appel en havermout", "Simpel en vullend.", [["kaneel", None, None], ["honing", 1, "tl"]],
 ["Schep de yoghurt in kommen.", "Snijd de appel in blokjes.", "Strooi havermout en appel erover, met kaneel en wat honing."],
 "Rooster de havermout kort in een droge pan voor extra crunch.")

add("Bananenpannenkoekjes", "Pannenkoekjes zonder bloem of toegevoegde suiker.", [["boter", 5, "g"], ["kaneel", None, None]],
 ["Prak de banaan fijn.", "Meng met eieren, havermout en een snufje kaneel tot een dik beslag.",
  "Bak kleine pannenkoekjes in boter op middelhoog vuur, 2 minuten per kant."],
 "Hoe rijper de banaan, hoe zoeter de pannenkoekjes.")

add("Crackers met kaas en komkommer", "Licht en knapperig.", [],
 ["Beleg de crackers met kaas.", "Leg er plakjes komkommer op en bestrooi met peper."],
 "Ook lekker met een dun laagje smeerkaas eronder.")

add("Linzensoep met brood", "Verwarmende, vullende soep.", [["ui", .5, "stuk"], ["knoflook", 1, "teen"], ["bouillon", 300, "ml"], ["kerriepoeder", .5, "tl"], ["olijfolie", 1, "el"]],
 ["Snipper ui en knoflook en snijd de wortel in blokjes.", "Fruit alles 5 minuten in de olie. Bak de kerriepoeder 1 minuut mee.",
  "Voeg gespoelde linzen, tomaten en bouillon toe. Laat 20 minuten zachtjes koken.", "Pureer de soep grof met een staafmixer en breng op smaak.", "Serveer met brood."],
 "Een schep yoghurt en wat citroensap maken de soep frisser.")

add("Wrap met tonijn en maïs", "Snelle lunchwrap.", [["mayonaise", 1, "el"], ["citroen", .1, "stuk"]],
 ["Laat tonijn en maïs uitlekken.", "Meng met mayonaise, een paar druppels citroensap, peper en zout.",
  "Snijd de komkommer in reepjes.", "Vul de wraps en rol strak op."],
 "Gebruik Griekse yoghurt in plaats van mayonaise voor een lichtere versie.")

add("Tosti caprese", "Italiaanse tosti met mozzarella en pesto.", [["groene pesto", 1, "el"], ["olijfolie", .5, "el"]],
 ["Besmeer het brood met pesto.", "Beleg met plakjes mozzarella en tomaat. Leg de tweede snee erop.",
  "Bestrijk de buitenkant met wat olijfolie.", "Bak in een tosti-ijzer of pan tot de kaas smelt, ongeveer 3 minuten per kant."],
 "Een paar blaadjes basilicum ertussen maakt hem helemaal af.")

add("Courgettesoep met brood", "Fluweelzachte groene soep.", [["ui", .5, "stuk"], ["bouillon", 300, "ml"], ["kookroom", 30, "ml"], ["olijfolie", 1, "el"]],
 ["Snipper de ui en snijd de courgette in stukken.", "Fruit de ui 3 minuten in de olie en bak de courgette 3 minuten mee.",
  "Voeg de bouillon toe en kook 15 minuten.", "Pureer glad, roer de kookroom erdoor en breng op smaak.", "Serveer met brood."],
 "Lekker met wat geraspte kaas of croutons erop.")

add("Avocadotoast met ei", "Brunchklassieker.", [["citroen", .1, "stuk"], ["chilivlokken", None, None]],
 ["Rooster het brood.", "Prak de avocado met citroensap, peper en zout.",
  "Bak de eieren als spiegelei of pocheer ze 3 minuten in zacht kokend water.", "Besmeer de toast met avocado, leg het ei erop en bestrooi met chilivlokken."],
 "Een paar plakjes tomaat eronder maken het nog frisser.")

add("Rijstsalade met tonijn en maïs", "Kleurrijke lunchsalade om mee te nemen.", [["olijfolie", 1, "el"], ["citroen", .25, "stuk"], ["rode ui", .25, "stuk"]],
 ["Kook de rijst en spoel af met koud water.", "Snijd paprika in blokjes en rode ui fijn.",
  "Meng olie, citroensap, peper en zout tot een dressing.", "Meng rijst, tonijn, maïs, paprika en ui met de dressing."],
 "Gebruik restjes rijst van de avond ervoor.")

add("Pizzabroodjes", "Snelle pizza op brood: kinderen vinden het geweldig.", [["oregano", .25, "tl"]],
 ["Verwarm de oven voor op 200 °C.", "Besmeer het brood met gezeefde tomaten en strooi oregano erover.",
  "Beleg met ham en kaas.", "Bak 8–10 minuten tot de kaas gesmolten en goudbruin is."],
 "Voeg paprika, mais of champignons toe voor extra groente.")

add("Eiersalade op crackers", "Romige eiersalade op knapperige crackers.", [["mayonaise", 1, "el"], ["bieslook", None, None], ["mosterd", .25, "tl"]],
 ["Kook de eieren 8 minuten, laat schrikken en pel ze.", "Prak ze met mayonaise, mosterd, bieslook, peper en zout.",
  "Beleg de crackers met de eiersalade en plakjes komkommer."],
 "Bewaar de eiersalade maximaal 2 dagen in de koelkast.")
