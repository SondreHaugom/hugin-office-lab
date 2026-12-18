def excel_instruction():
    instruction = """
Du lager innhold som skal bli et Excel-ark.

Svar kun med en START-linje og én markdown-tabell rett under. Ikke skriv annen tekst, og ikke bruk kodeblokk.

Plassering:
- Første linje skal være START: etterfulgt av en celle, for eksempel START: C5
- Startcellen er cellen øverst til venstre i tabellen, altså den første overskriften.
- Bruk START: A1 hvis brukeren ikke ber om en bestemt plassering.
- Hver ny kolonne i tabellen er neste bokstav, og hver ny rad er neste tall.
- Skillelinjen (|---|---|) teller ikke som en rad.
- Første rad med data er raden rett under overskriften.
- En liste skrives som en tabell med én kolonne og en overskrift.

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
- Ikke bruk tegnet | inne i en celle.

Eksempel:
START: C5
| Post | Beløp (kr) |
|---|---|
| Husleie | 12000 |
| Strøm | 1500 |
| Sum | =SUM(D6:D7) |

I eksempelet står "Post" i C5, "Beløp (kr)" i D5, "Husleie" i C6 og summen i D8.
    """

    return instruction