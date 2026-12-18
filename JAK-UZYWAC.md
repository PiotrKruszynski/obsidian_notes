# Jak używać

Vault ma trzy części: źródła (`2 - Source Materials`, inbox `1 - Raw Notes`), wiki pisaną przez agenta (`5 - Notes`, `6 - Recepty`) i fiszki do Anki (`3 - Fiszki`). Zasady dla agenta są w `AGENTS.md`.

## Szukanie

- **Znasz nazwę albo skrót:** Quick Switcher (`Cmd+O`, na iPhonie ikona na dolnym pasku). Wpisz "etl", "elt" albo "hurtownia": notatki mają aliasy PL, EN i skróty.
- **Nie znasz nazwy:** otwórz `index.md` i szukaj w pliku. Każda notatka ma tam jedną linię z opisem.
- **Szukasz w treści:** wyszukiwanie Obsidiana (`Cmd+Shift+F`).
- **Pytanie przekrojowe:** agent, hasło `znajdź [pytanie]` albo `odpowiedz [pytanie]`.

## Rytm

| Kiedy | Ty | Agent | Czas |
|---|---|---|---|
| Na zajęciach | screeny i luźne linijki do `1 - Raw Notes` | nic | 0 |
| Po zajęciach | `ingest [plik]`, czytasz streszczenie, wybierasz fiszki | strona źródła, pojęcia, narzędzia, recepty, propozycje fiszek | 30-40 min |
| Codziennie | AnkiMobile, cała kolejka | nic | 5-10 min |
| Raz w tygodniu | `feynman [pojęcie]`: tłumaczysz bez zaglądania do notatki | pyta, zapisuje twoją odpowiedź do "Moimi słowami" | 15 min |
| 3 tygodnie przed egzaminem | `egzamin [przedmiot]` | pytania otwarte, ocena po odpowiedzi | 2-3 x 30 min |
| Przed rozmową | `rozmowa [temat]` | pytania z sekcji "Na rozmowie" i dopytania | 2-3 x 30 min |
| Potrzebujesz komendy | Quick Switcher, recepta po aliasie | `znajdź` | 1 min |
| Raz w miesiącu | akceptujesz listę poprawek | `lint` | 15 min |

## Zasady, które robią różnicę

- Sekcję "Moimi słowami" piszesz tylko ty. Agent jej nie wypełnia.
- Fiszka to pytanie, nie notatka. Powstaje dopiero z pojęcia, które rozumiesz.
- Do fiszek nie idą komendy. Komendy są w receptach.
- 4 nowe karty dziennie. Gdy sesja 3 dni z rzędu trwa ponad 10 minut, ustaw nowe karty na 0, aż wrócisz do normy.
- Starych notatek nie przepisujesz hurtem. Notatka dostaje nowy układ wtedy, gdy jej używasz.

## Jednorazowa konfiguracja

1. Mac: Anki desktop z dodatkiem AnkiConnect, konto AnkiWeb.
2. Obsidian na Macu: wtyczka Yanki, folder `3 - Fiszki`, synchronizacja z AnkiWeb po wysłaniu kart.
3. Anki, opcje talii: FSRS włączony, desired retention 0,90, nowe karty 4 dziennie, limit powtórek 9999.
4. iPhone: AnkiMobile, logowanie do AnkiWeb, widżet na ekranie głównym.
5. Vault na iPhonie: Obsidian Sync. Git zostaje na Macu jako backup, bez `git pull`.
6. Obsidian, ustawienia: domyślne miejsce nowych notatek `1 - Raw Notes`, włączony core plugin Backlinks.

## Narzędzia w vaulcie

- `python3 tools/build_index.py` buduje `index.md` z frontmatter. Agent uruchamia go po każdej operacji.
- `python3 tools/lint.py` wypisuje martwe linki, sieroty, notatki seed i braki we frontmatter.
- `log.md` to dziennik operacji agenta.
- Stan sprzed przebudowy z 18.12.2026: tag gita `przed-migracja`.
