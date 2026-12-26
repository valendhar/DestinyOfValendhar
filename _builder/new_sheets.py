"""The new Modern Anime sheets of props, wooden pieces, houses, animals and plants (job lists w20-w25), grouped for the Concept Art pages.
(id prefix, number of sheets, (name en, de)). A sheet shows as soon as it is drawn; nothing is shown for one that is missing."""
SHOPS = [("G01", 3, ("Potion bottles and flasks", "Trankflaschen und Phiolen")), ("G02", 2, ("Jars, tins and remedies", "Gläser, Dosen und Heilmittel")),
         ("G03", 3, ("General store", "Krämerladen")), ("G04", 2, ("Bakery and sweets", "Bäckerei und Süßes")), ("G05", 2, ("Food and drink", "Speisen und Getränke")),
         ("G06", 1, ("Butcher, fishmonger and smokehouse", "Metzger, Fischhändler und Räucherei")), ("G07", 3, ("Tailor, cloth and dyer", "Schneiderei, Stoffe und Färberei")),
         ("G08", 1, ("Shoemaker and tanner", "Schuhmacher und Gerber")), ("G09", 2, ("Smith and metal goods", "Schmied und Metallwaren")),
         ("G10", 3, ("Glass, clay, baskets and candles", "Glas, Ton, Körbe und Kerzen")), ("G11", 2, ("Instruments, books and paper", "Instrumente, Bücher und Papier"))]
PLACES = [("G12", 3, ("The inn", "Das Gasthaus")), ("G13", 2, ("Mage tower and rune court", "Magierturm und Runenhof")), ("G14", 2, ("Hunters' Lodge", "Jägerhütte")),
          ("G15", 2, ("Barracks and gates", "Kaserne und Tore")), ("G16", 2, ("Town hall and vault", "Rathaus und Schatzkammer")), ("G17", 1, ("Chapel and graveyard", "Kapelle und Friedhof")),
          ("G18", 1, ("Stables and post", "Stall und Post")), ("G19", 2, ("Cooper, carpenter and sawmill", "Küfer, Zimmerei und Sägewerk")), ("G20", 2, ("Mill and farm", "Mühle und Hof")),
          ("G21", 2, ("Bathhouse and wash place", "Badehaus und Waschplatz")), ("G22", 3, ("Homes and yards", "Häuser und Höfe"))]
STREET = [("G23", 4, ("Street and square", "Gasse und Platz")), ("G24", 2, ("Signs and boards", "Schilder und Tafeln")), ("G26", 2, ("Carts and transport", "Karren und Transport")),
          ("G28", 4, ("Festivals and seasons", "Feste und Jahreszeiten"))]
BUILT = [("G25", 8, ("Wooden bridges, stairs and platforms", "Brücken, Treppen und Plattformen aus Holz")), ("G27", 4, ("Stone, metal, cloth and wicker", "Stein, Metall, Stoff und Flechtwerk"))]
FINDS = [("G29", 4, ("Chests, switches and way stones", "Truhen, Schalter und Wegsteine")), ("G30", 2, ("Dungeon and mystery", "Verlies und Geheimnis")), ("G31", 3, ("Camps and hamlets", "Lager und Weiler"))]
HOUSES = [(478, ("Bathhouse", "Badehaus")), (479, ("Glassmaker's hut", "Glashütte")), (480, ("Schoolhouse", "Schulhaus")), (481, ("Tailor's shop", "Schneiderei")),
          (482, ("Shoemaker's shop", "Schuhmacherei")), (483, ("Candle shop", "Kerzenladen")), (484, ("Potter's yard", "Töpferhof")), (485, ("Post station", "Poststation")),
          (486, ("Roofer's attic home", "Dachwohnung des Dachdeckers")), (487, ("Hamlet cottages", "Häuser im Weiler")), (488, ("Watch post on the Ramparts", "Wachposten an der Landwehr")),
          (489, ("Tannery by the stream", "Gerberei am Bach")), (490, ("Instrument workshop", "Instrumentenwerkstatt")), (491, ("Dyer's house", "Färberhaus")),
          (492, ("Goose girl's shed", "Schuppen der Gänsemagd")), (493, ("Giant oak house", "Haus in der Rieseneiche")), (494, ("Ruin of an Aldhar pavilion", "Ruine eines Pavillons der Aldhar"))]
ANIMALS = [("G33", 5, ("Forest animals", "Tiere im Wald")), ("G35", 4, ("Birds", "Vögel")), ("G36", 6, ("Water and small animals", "Wasser- und Kleintiere")), ("G34", 5, ("Farm animals", "Hoftiere"))]
PLANTS = [("G38", 6, ("Trees", "Bäume")), ("G39", 4, ("Flowers", "Blumen")), ("G40", 3, ("Ground plants and mushrooms", "Bodenpflanzen und Pilze")), ("G41", 3, ("Water plants and finds", "Wasserpflanzen und Funde"))]


def rows(groups):
    return [(f"NEW-{g}-{k}", (f"{e} {k}" if n > 1 else e, f"{d} {k}" if n > 1 else d)) for g, n, (e, d) in groups for k in range(1, n + 1)]


def houses():
    return [(f"NEW-G32-{n}", t) for n, t in HOUSES]
