def dec_to_bin(cislo1:int | str) -> str:
    # funkce prevede cislo na binarni reprezentaci (cislo muze byt str i int!!!)
    # 7 -> "111"
    # 5 -> "101"
    
    try:
        cislo:int = int(cislo1)
    except Exception as e:
        print(f"Chyba {e}")
    vysledek:str =""
    exponent:int = 0

    if (cislo == 0):
        return "0"
    elif (cislo < 0):
        raise ValueError("Kód nedokáže počítat se zápornými čísly.")
    else:
        while(cislo >= (2**exponent + 1)):
            exponent += 1

    while(exponent >= 0):
        if ((2**exponent) <= cislo):
            vysledek += "1"
            cislo -= 2**exponent
        else:
            vysledek += "0"
        exponent -= 1

    return vysledek.lstrip("0")

def test_bin_to_dec() -> None: # lepsi nazev test_dec_to_bin
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"

if __name__ == "__main__":
    test_bin_to_dec()