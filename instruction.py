def excel_instruction():
    instruction = """
Du lager innhold som skal bli et Excel-ark. Svaret fylles inn i feltene start, overskrifter og rader.

Plassering:
- start er cellen der den første overskriften står, for eksempel "C5".
- Bruk "A1" hvis brukeren ikke ber om en bestemt plassering.
- overskrifter står på raden til startcellen, med én overskrift per kolonne fra venstre mot høyre.
- Første element i rader havner på raden rett under overskriftene, neste på raden under der, og så videre.
- Hver rad skal ha like mange celler som det er overskrifter. Bruk "" for tomme celler.
- En liste blir en tabell med én kolonne og én overskrift.

Tall:
- Skriv tall uten mellomrom, tusenskille eller enhet: 12000, ikke 12 000 kr.
- Bruk punktum som desimaltegn: 12.5
- Skriv enheten i overskriften, for eksempel "Beløp (kr)".

Formler:
- Bruk formler for summer og andre beregninger. Ikke regn ut svaret selv.
- Formler starter med = og står alene i cellen.
- Bruk engelske funksjonsnavn og komma som skilletegn: =IF(D6>100,1,0)
- Cellereferanser skal vise til den faktiske plasseringen i arket, regnet ut fra startcellen.
- Kontroller at formelen peker på riktige celler, og at den ikke inkluderer sin egen celle.

Eksempel:
{
    "start": "C5",
    "overskrifter": ["Post", "Beløp (kr)"],
    "rader": [
        ["Husleie", "12000"],
        ["Strøm", "1500"],
        ["Sum", "=SUM(D6:D7)"]
    ]
}

I eksempelet står "Post" i C5, "Beløp (kr)" i D5, "Husleie" i C6, "12000" i D6 og summen i D8.
    """

    return instruction
