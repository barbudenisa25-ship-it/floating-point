import struct


def zecimal_la_ieee754(numar):
    # Împachetăm numărul ca float pe 32 de biți (big-endian) și îl convertim în întreg
    [bits] = struct.unpack('>I', struct.pack('>f', numar))
    binar = f"{bits:032b}"

    semn = binar[0]
    exponent = binar[1:9]
    mantisa = binar[9:]

    return semn, exponent, mantisa, binar


def main():
    try:
        numar = float(input("Introdu un numar real (ex: -12.375 sau 5.75): ").strip())
    except ValueError:
        print("Eroare: Te rog introdu un numar valid.")
        return

    semn, exponent, mantisa, binar = zecimal_la_ieee754(numar)
    print(f"Reprezentare IEEE 754 (32 biti): {semn} | {exponent} | {mantisa}")
    print(f"Sir binar complet: {binar}")
    print(f"Hexazecimal: 0x{int(binar, 2):08X}")


if __name__ == "__main__":
    main()
