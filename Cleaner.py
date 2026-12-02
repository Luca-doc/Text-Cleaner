-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA512

import re
import sys
import unicodedata

# Mappa degli omoglifi cirillici (e greci) visivamente identici all'alfabeto latino
OMOGLIFI = {
    "\u0430": "a", "\u0435": "e", "\u0456": "i", "\u0458": "j",
    "\u043e": "o", "\u0440": "p", "\u0441": "c", "\u0443": "y",
    "\u0445": "x", "\u0455": "s", "\u03bf": "o",
    "\u0410": "A", "\u0412": "B", "\u0415": "E", "\u0406": "I",
    "\u0408": "J", "\u041a": "K", "\u041c": "M", "\u041d": "H",
    "\u041e": "O", "\u0420": "P", "\u0421": "C", "\u0422": "T",
    "\u0425": "X", "\u0405": "S", "\u039f": "O",
}


def pulisci_testo(testo: str) -> tuple[str, int, int, set[str]]:
    invisibili_rimossi = 0
    omoglifi_sostituiti = 0
    caratteri_filtrati = []

    for ch in testo:
        if unicodedata.category(ch) == "Cf":
            invisibili_rimossi += 1
            continue
        if ch in OMOGLIFI:
            caratteri_filtrati.append(OMOGLIFI[ch])
            omoglifi_sostituiti += 1
            continue
        caratteri_filtrati.append(ch)

    testo_pulito = "".join(caratteri_filtrati)

    sostituzioni_tipografiche = {
        "\u2018": "'", "\u2019": "'",
        "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-",
    }
    for orig, norm in sostituzioni_tipografiche.items():
        testo_pulito = testo_pulito.replace(orig, norm)

    righe_pulite = []
    for riga in testo_pulito.splitlines():
        riga_norm = "".join(
            " " if (unicodedata.category(c) == "Zs" or c == "\t") else c
            for c in riga
        )
        riga_norm = re.sub(r" {2,}", " ", riga_norm).strip()
        righe_pulite.append(riga_norm)

    risultato = "\n".join(righe_pulite)

    caratteri_sospetti = set()
    for ch in risultato:
        if ord(ch) > 127 and ch not in "àèéìòùÀÈÉÌÒÙ█€°§":
            caratteri_sospetti.add(f"{ch} (U+{ord(ch):04X})")

    return risultato, invisibili_rimossi, omoglifi_sostituiti, caratteri_sospetti


if __name__ == "__main__":
    print("Incolla il testo qui sotto.")
    print("Quando hai finito, premi INVIO, poi CTRL+Z e INVIO (su Windows) oppure CTRL+D (su Linux/Mac):\n")

    testo_originale = sys.stdin.read()
    testo_finale, n_inv, n_omo, sospetti = pulisci_testo(testo_originale)

    print("\n" + "=" * 50)
    print(f"Caratteri invisibili rimossi: {n_inv}")
    print(f"Omoglifi cirillici/greci neutralizzati: {n_omo}")
    if sospetti:
        print("ATTENZIONE - Altri caratteri non standard:", ", ".join(sorted(sospetti)))
    print("=" * 50)
    print("\nTESTO PULITO:\n")
    print(testo_finale)
    print("\n" + "=" * 50)

-----BEGIN PGP SIGNATURE-----

wroEARYKAG0FgmsQaWcJEGk+RdxQv29tRRQAAAAAABwAIHNhbHRAbm90YXRp
b25zLm9wZW5wZ3Bqcy5vcmfFJ1WVMyuxvthHk7q/6ZQISTk4nrbwZ3OAPw+L
jA/8ixYhBKvM1XApJFO5swRoPGk+RdxQv29tAAAWqgD2MW3mOln5GYl2uE6s
IGSDCD8wkKlCqfCg7MqVS6nlFQD/TnX8RYc++2D9hUKx+lmOBI+di6BlZeo5
OXU+eV5g2A4=
=PYBX
-----END PGP SIGNATURE-----
