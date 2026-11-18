def je_tah_mozny(figurka, cilova_pozice, obsazene_pozice):
    aktualni_pozice = figurka["pozice"]
    typ = figurka["typ"]
    radek, sloupec = cilova_pozice
    if not (1 <= radek <= 8 and 1 <= sloupec <= 8):
        return False
    if cilova_pozice in obsazene_pozice:
        return False
    dx = abs(cilova_pozice[0] - aktualni_pozice[0])
    dy = abs(cilova_pozice[1] - aktualni_pozice[1])
    if typ == "král":
        if dx <= 1 and dy <= 1 and (dx != 0 or dy != 0):
            return True
    elif typ == "jezdec":
        if (dx == 2 and dy == 1) or (dx == 1 and dy == 2):
            return True
        
    return False


if __name__ == "__main__":
    kral = {"typ": "král", "pozice": (4, 4)}
    jezdec = {"typ": "jezdec", "pozice": (3, 3)}
    obsazene_pozice = {(4, 4), (5, 5), (3, 5)}

    print(je_tah_mozny(kral, (5, 5), obsazene_pozice))  
    print(je_tah_mozny(kral, (5, 4), obsazene_pozice))  
    print(je_tah_mozny(kral, (6, 6), obsazene_pozice))  
    print(je_tah_mozny(kral, (0, 4), obsazene_pozice))  
    
    print(je_tah_mozny(jezdec, (5, 4), obsazene_pozice))  
    print(je_tah_mozny(jezdec, (5, 5), obsazene_pozice))  
    print(je_tah_mozny(jezdec, (4, 6), obsazene_pozice))  
    print(je_tah_mozny(jezdec, (10, 3), obsazene_pozice)) 