---
tags:
  - word
---

# Skróty klawiszowe MS Word – Edycja pracy dyplomowej

Zestawienie najprzydatniejszych skrótów klawiszowych do formatowania tekstu, zarządzania strukturą, przypisami oraz czyszczenia stylów w pracach dyplomowych.

---

## 1. Typografia i usuwanie wiszących spójników

| Skrót klawiszowy | Działanie | Zastosowanie w pracy dyplomowej |
| :--- | :--- | :--- |
| `Ctrl` + `Shift` + `Spacja` | **Twarda spacja** (spacja niełamliwa) | Wstawiana po spójnikach jednoznakowych (*w*, *z*, *i*, *o*, *a*), aby nie wisiały na końcach wierszy. |
| `Shift` + `Enter` | **Miękki enter** (złamanie wiersza) | Przejście do nowej linii bez tworzenia nowego akapitu (nie psuje interlinii akapitowej). |
| `Ctrl` + `-` *(klawiatura num.)* | **Półpauza** (–) | Standardowy myślnik wtrącenia lub oznaczania zakresów liczbowych (np. *s. 12–15*). |
| `Ctrl` + `Shift` + `-` *(zwykły)* | **Łącznik nierozdzielający** | Zapobiega rozdzielaniu wyrazów złożonych lub numerów z dywizem przy łamaniu wiersza. |

---

## 2. Struktura dokumentu i spisy treści

| Skrót klawiszowy | Działanie | Zastosowanie w pracy dyplomowej |
| :--- | :--- | :--- |
| `Ctrl` + `Enter` | **Wymuszony podział strony** | Rozpoczynanie nowych rozdziałów zawsze od nowej strony (zamiast wielokrotnego Entera). |
| `Alt` + `Shift` + `←` / `→` | **Zmiana poziomu nagłówka** | Szybka zmiana stylu (*Nagłówek 1*, *Nagłówek 2*, *Nagłówek 3*), kluczowa dla automatycznego spisu treści. |
| `Alt` + `Shift` + `↑` / `↓` | **Przesunięcie akapitu / sekcji** | Bezpieczne przesuwanie całego bloku tekstu lub nagłówka w górę/dół bez używania schowka. |

---

## 3. Przypisy, bibliografia i pola dynamiczne

| Skrót klawiszowy | Działanie | Zastosowanie w pracy dyplomowej |
| :--- | :--- | :--- |
| `Ctrl` + `Alt` + `F` | **Wstaw przypis dolny** | Szybkie dodanie tradycyjnego przypisu u dołu strony (*Footnote*). |
| `Ctrl` + `Alt` + `D` | **Wstaw przypis końcowy** | Dodanie przypisu na końcu dokumentu lub sekcji (*Endnote*). |
| `F9` | **Aktualizacja pól** | Odświeżenie automatycznego spisu treści, listy rysunków, tabel oraz numeracji pól. |
| `Shift` + `F9` | **Pokaż kod / wynik pola** | Podgląd formuły dynamicznej (np. kodu pola bibliograficznego lub odwołania krzyżowego). |

---

## 4. Czyszczenie i kopiowanie formatowania

| Skrót klawiszowy | Działanie | Zastosowanie w pracy dyplomowej |
| :--- | :--- | :--- |
| `Ctrl` + `Shift` + `C` | **Kopiuj formatowanie** | Skopiowanie stylu i formatu zaznaczonego tekstu. |
| `Ctrl` + `Shift` + `V` | **Wklej formatowanie** | Nałożenie skopiowanego stylu na inny fragment tekstu. |
| `Ctrl` + `Spacja` | **Wyczyść formatowanie znaków** | Usunięcie ręcznych pogrubień, kursyw i kolorów (przywraca styl domyślny czcionki). |
| `Ctrl` + `Q` | **Wyczyść formatowanie akapitu** | Usunięcie ręcznych wcięć i niestandardowej interlinii (przywraca styl akapitu bazowego). |
| `Ctrl` + `Shift` + `8` *(lub `Ctrl` + `*`)* | **Pokaż znaki niewidoczne** | Weryfikacja podwójnych spacji, twardych spacji, tabulatorów i podziałów sekcji. |

# Konfiguracja MS Word na wzór LaTeX-a (Dyscyplina i blokada formatowania)

Aby duży dokument (np. praca dyplomowa) zachowywał rygorystyczną spójność typograficzną i semantyczną na wzór silnika LaTeX-a, należy wyeliminować ad-hoc formatowanie ręczne (tzw. inline styles) i wymusić stosowanie wyłącznie predefiniowanych stylów logicznych.

---

## 1. Wstępna konfiguracja geometrii i stylów bazowych

Przed wpisaniem jakiejkolwiek treści należy zdefiniować „klasy dokumentu”:

### A. Geometria strony (Układ)
* **Format:** A4.
* **Marginesy:**
  * Druk jednostronny: 2,5 cm ze wszystkich stron (często 3,0–3,5 cm z lewej na oprawę).
  * Druk dwustronny: Marginesy lustrzane (*Wewnętrzny*: 3,0–3,5 cm, *Zewnętrzny*: 2,0 cm, *Góra/Dół*: 2,5 cm).
* **Nagłówek i stopka:** Opcja **Inne na pierwszej stronie** oraz **Inne na stronach parzystych i nieparzystych** (dla druku dwustronnego).

### B. Hierarchia stylów (`Normalny` + `Nagłówki`)
* **Styl `Normalny` (Podstawa tekstu):**
  * Czcionka: Times New Roman 12 pt / Calibri 11 pt / Georgia 11 pt.
  * Wyrównanie: Wyjustowane (`Ctrl + J`).
  * Interlinia: 1,25 lub 1,5 wiersza (bez pustych enterów między akapitami).
  * Odstępy akapitu: *Przed*: 0 pt, *Po*: 4–6 pt (lub standardowe wcięcie pierwszego wiersza 0,5–1,25 cm przy *Po*: 0 pt).
  * Zakładka **Podziały wiersza i strony**:
    * Zaznaczone: **Kontrola bękartów i wdów** (zapobiega pojedynczym wierszom na początku/końcu strony).
* **Style `Nagłówek 1`, `Nagłówek 2`, `Nagłówek 3`:**
  * Każdy nagłówek musi mieć zaznaczone: **Razem z następnym** (nagłówek nigdy nie zostanie sam na dole strony) oraz **Zachowaj wiersze razem**.
  * `Nagłówek 1`: dodatkowo zaznaczona opcja **Podział strony przed** (automatyczny start każdego rozdziału od nowej strony, bez wprowadzania ręcznych podziałów).

---

## 2. Blokada modyfikacji ręcznych (Tryb quasi-LaTeX)

Word umożliwia twarde zablokowanie formatowania bezpośredniego, zmuszając autora do korzystania wyłącznie z zatwierdzonej palety stylów.

### Krok po kroku: Ograniczenie formatowania
1. Przejdź do zakładki: **Recenzja** $\rightarrow$ **Chroń** $\rightarrow$ **Ogranicz edytowanie** (lub menu *Deweloper* $\rightarrow$ *Ogranicz edytowanie*).
2. W sekcji **1. Ograniczenia formatowania**:
   * Zaznacz: **Ogranicz formatowanie do wybranych stylów**.
   * Kliknij link: **Ustawienia...**.
3. W oknie ustawień stylów:
   * Kliknij przycisk **Brak** (odznacza wszystkie style), a następnie zaznacz wyłącznie niezbędne style semantyczne:
     * `Normalny`
     * `Nagłówek 1`, `Nagłówek 2`, `Nagłówek 3`
     * `Podpis` (dla rysunków i tabel)
     * `Tekst przypisu dolnego` / `Odwołanie do przypisu dolnego`
     * `Cytat blokowy`
     * `Styl bibliograficzny`
     * `Fragment kodu` / `Tekst o stałej szerokości` (jeśli dotyczy)
   * W sekcji opcji formatowania **odznacz**:
     * *Zezwalaj na zmianę motywów lub schematów*.
     * *Zezwalaj na przełączanie zestawu stylów szybkiego*.
     * Zaznacz: **Blokuj formatowanie ręczne** / **Zabroń nadpisywania stylów**.
4. W sekcji **2. Ograniczenia edycji**:
   * Pozostaw pole odznaczone (chcesz móc edytować tekst) LUB wybierz **Brak zmian (tylko do odczytu)** z zaznaczeniem całego dokumentu jako wyjątku dla użytkownika (umożliwia pisanie tekstu, ale całkowicie blokuje pasek narzędzi formatowania czcionki i akapitu).
5. W sekcji **3. Rozpocznij wymuszanie**:
   * Kliknij **Tak, rozpocznij wymuszanie ochrony**.
   * (Opcjonalnie) Wpisz hasło lub zostaw puste, aby zatwierdzić blokadę.

> **Efekt:** Wszystkie przyciski bezpośredniej zmiany czcionki, jej rozmiaru, koloru, pogrubienia czy marginesów na wstążce *Narzędzia główne* zostają wyszarzone. Tekst można formatować wyłącznie przypisując mu styl z dozwolonej listy.

---

## 3. Opcje zaawansowane Worda eliminujące „pływanie” dokumentu

W menu: **Plik** $\rightarrow$ **Opcje** $\rightarrow$ **Zaawansowane**:

### A. Wklejanie i zachowanie schowka (Kluczowe!)
* **Wklejanie w obrębie tego samego dokumentu:** *Zachowaj tylko tekst* lub *Użyj stylów docelowych*.
* **Wklejanie między dokumentami:** *Użyj stylów docelowych*.
* **Wklejanie z innych programów (przeglądarka, PDF):** **Zachowaj tylko tekst**.
  *(Zapobiega to wklejaniu obcych czcionek, stylów HTML i ukrytych tabel do pracy dyplomowej).*

### B. Opcje edycji
* **Odznacz:** *Śledź formatowanie*.
* **Odznacz:** *Oznacz niespójności formatowania* (niepotrzebne przy twardej blokadzie stylów).
* **Zaznacz:** *Użyj klawisza Insert do sterowania trybem zastępowania* (wg preferencji).

### C. Opcje Autokorekty (Narzędzia sprawdzające $\rightarrow$ Opcje Autokorekty)
W zakładce **Autoformatuj podczas wpisywania**:
* **Wyłącz:** *Automatyczne listy punktowane i numerowane* (wstawianie automatycznych list z ręki niszczy marginesy; listy powinny opierać się o zdefiniowane style akapitowe).
* **Wyłącz:** *Zwykłe cudzysłowy na cudzysłowy drukarskie* (opcjonalnie, jeśli wklejasz kod/skrypty).

---

## 4. Dyscyplina obiektów pływających (Rysunki, Tabele, Wzory)

Podobnie jak w środowisku `figure` / `table` w LaTeX-u:

1. **Rysunki:**
   * Formatowanie układu grafiki: Zawsze **Równo z tekstem** (*In line with text*). Nigdy nie stosuj opływania (*Ramka*, *Przenikanie*), które jest główną przyczyną rozjeżdżania się stron w Wordzie.
   * Wyśrodkowanie rysunku: Przypisz rysunkowi dedykowany styl akapitu (np. `Rysunek-Wyśrodkowany` z parametrem *Razem z następnym*).
2. **Podpisy:**
   * Zawsze wstawiane przez: **Odwołania** $\rightarrow$ **Wstaw podpis** (etykieta *Rysunek* lub *Tabela*).
   * Podpis rysunku pod obiektem, podpis tabeli nad obiektem.
   * Do numerów w tekście odwołuj się wyłącznie przez **Odwołania** $\rightarrow$ **Odwołanie krzyżowe** (odpowiednik `\ref{fig:...}`).#### Ustawienia
