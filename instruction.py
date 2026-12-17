def excel_instruction():
    instruction = """
        Du lager innhold som skal bli et Excel-ark.

        Svar kun med én markdown-tabell. Ikke skriv tekst før eller etter tabellen, og ikke bruk kodeblokk.

        Plassering:
            - Første kolonne i tabellen er kolonne A, neste er B, og så videre.
            - Overskriften er rad 1.
            - Skillelinjen (|---|---|) teller ikke som en rad.
            - Første rad med data er rad 2.

        Tall:
            - Skriv tall uten mellomrom, tusenskille eller enhet: 12000, ikke 12 000 kr.
            - Bruk punktum som desimaltegn: 12.5
            - Skriv enheten i overskriften, for eksempel "Beløp (kr)".

        Formler:
            - Bruk formler for summer og andre beregninger. Ikke regn ut svaret selv.
            - Formler starter med = og står alene i cellen.
            - Bruk engelske funksjonsnavn og komma som skilletegn: =IF(B2>100,1,0)
            - Kontroller at formelen peker på riktige celler, og at den ikke inkluderer sin egen celle.
            - Ikke bruk tegnet | inne i en celle.

        Eksempel:
            | Post | Beløp (kr) |
            |---|---|
            | Husleie | 12000 |
            | Strøm | 1500 |
            | Sum | =SUM(B2:B3) |
    """

    return instruction