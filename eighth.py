def bin_to_dec(binarni_cislo):
    # funkce spocita hodnotu predavaneho binarniho cisla (binarni_cislo muze byt str i int!!!)
    # 111 -> 7
    # "101" -> 5
    try:
        binnary:str = str(binarni_cislo)
        total:int = 0
        exponent:int = 0
        for i in range(len(binnary) - 1, -1, -1):
            #print(binnary[i])
            if (binnary[i] == "1"):
                total += 2**exponent
            exponent += 1
    except Exception as e:
        print(f"Nastala velice neočekávaná chyba {e}.")
    return total


def test_bin_to_dec():
    assert bin_to_dec("0") == 0
    assert bin_to_dec(1) == 1
    assert bin_to_dec("100") == 4
    assert bin_to_dec(101) == 5
    assert bin_to_dec("010101") == 21
    assert bin_to_dec(10000000) == 128

test_bin_to_dec()