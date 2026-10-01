* Kanały 1 – 10: Zaprogramowane jako otwarte, analogowe.  
* Kanały 11 – 16: Zaprogramowane jako cyfrowe (GMSK) z włączonym szyfrowaniem
* czarny przycisk (SK1) - to przycisk "Monitor" do wyłączania blokady szumów i nasłuchiwania bardzo słabych sygnałów. Jednak najważniejsza uwaga z tekstu to: Monitor działa wyłącznie na kanałach analogowych. Jeśli jesteś na kanale szyfrowanym i go wciśniesz, radio nie zaszumi. To drugi sposób na błyskawiczne sprawdzenie, w jakim trybie pracuje dany kanał.
* Oznaczenia świetlne diody W trybie szyfrowanym przy nadawaniu dioda świeci na czerwono, a po puszczeniu przycisku nadawania (PTT) krótko mrugnie na żółto. Kiedy ktoś do Ciebie nadaje w trybie szyfrowanym, dioda świeci na żółto.


####
* UHF400-480MHz, full-band reception and transmission*
* 16-Channel memory, can be digital channel, analog channel
* 51 Groups of standard CTCSS, 105 groups of standard DCS, support non-standard analog CTCSS
* 4 Groups of squelch: Normally open, Normal, Strengthened, Strict
* VOX voice-activated emission and 5-Level voice-activated level setting
* Channel scan and scan channel addition (analog channel, digital channel)
* High and low transmit power selection



#### funkcje
Przy wyłączonym radiu ustawiasz odpowiedni kanał, wciskasz i trzymasz PTT (żółty) + SK1 (czarny), a następnie włączasz radio pokrętłem.

Kanał | Funkcja włączana / wyłączana | Zastosowanie w terenie
-- | -- | --
1 | Kopiowanie częstotliwości (Sweep) | Zgrywanie radia z obcymi krótkofalówkami.
2 | Klonowanie bezprzewodowe | Przesyłanie swoich ustawień na radio.
5 | VOX on/off(Aktywacja głosem) | Rozmowa bez wciskania żółtego przycisku (PTT). (np. podczas jazdy lub pracy).
10 | Komunikaty głosowe (Wyciszenie) | Przejście w tryb dyskretny (tylko piknięcia, brak głosu).
14 | Skaner kanałów szyfrowanych | Automatyczne szukanie, czy ktoś z rodziny nadaje.
15 | Zmiana języka (ENG / CN) | Powrót do angielskiego w razie przypadkowej zmiany.
16 | Skaner kanałów analogowych | Automatyczne szukanie obcych rozmów na otwartych kanałach.

#### Wyłączenie "gadaczki" (Komunikatów głosowych)

Jeśli głośny głos informujący o numerze kanału i szyfrowaniu ("Channel One", "Encryption") przeszkadza w domu lub w terenie, możesz zmienić go na dyskretne, krótkie piknięcie.

Jak to wyciszyć (krok po kroku):
* Włącz radio i ustaw je na kanał 10.
* Wyłącz całkowicie radio górnym pokrętłem.
* Wciśnij jednocześnie i trzymaj dwa boczne przyciski: żółty nadawania (PTT) oraz mały czarny pod nim (SK1).
* Cały czas trzymając je wciśnięte, włącz radio pokrętłem.
* Głos zniknie. Aby go przywrócić, wystarczy powtórzyć dokładnie tę samą procedurę.

#### Kody CTCSS / DCS
Jeśli ustawisz na analogowym kanale kod CTCSS, Twój Baofeng otworzy głośnik tylko wtedy, gdy usłyszy nadawcę z tym samym kodem. Nie będziesz słyszeć rozmów innych ludzi na tym kanale (np. budowlańców z okolicy), co daje wrażenie "prywatnego kanału".

Kody te blokują odbiór u Ciebie, ale nie ukrywają Twojej transmisji. Ktoś, kto nasłuchuje na Quanshengu bez ustawionych kodów CTCSS, usłyszy Twoją rozmowę czysto i wyraźnie. Dlatego do prawdziwej prywatności musicie używać cyfrowego szyfrowania z kanałów 11-16, a kody CTCSS traktować tylko jako filtr antyszumowy na kanałach analogowych (PMR).


#### Quick group formation (Klonowanie ustawień na inne radia)
Jeśli zestroisz idealnie jedno "główne" radio (np. ustawisz odpowiednie kanały cyfrowe i analogowe przez kabel), możesz przenieść tę konfigurację w powietrzu na pozostałe egzemplarze, bez podłączania ich do PC.
* Ustaw oba radia (główne i docelowe) na kanał 2.
* Wyłącz je, a następnie wciśnij i trzymaj na obu PTT + SK1 (oba boczne przyciski) i włącz zasilanie. Usłyszysz piknięcie.
* Na głównym radiu wciśnij przycisk nadawania (PTT). Zacznie się bezprzewodowe przesyłanie całej tabeli 16 kanałów do drugiego radia.
#### Frequency sweep (Kopiowanie częstotliwości z powietrza)
Ta funkcja to "skaner-kopierka", która idealnie zgra się z Twoim nowym Quanshengiem. Pozwala przypisać do pustego kanału w Baofengu częstotliwość, na której ktoś właśnie nadaje w bliskiej odległości.
*  Ustaw Baofenga na kanał 1, przytrzymaj PTT + SK1 i włącz radio. Zielona dioda zacznie migać.
* Wciśnij krótko czarny przycisk SK1, aby rozpocząć nasłuch (dioda świeci ciągłym światłem).
* Weź Quanshenga i nadaj sygnał na interesującej Cię częstotliwości analogowej (np. PMR). Baofeng go przechwyci, "piknie" dwa razy i przypisze na stałe do kanału 1.
* Następnie przekręcasz pokrętło Baofenga na kanał 2, znów wciskasz SK1, nadajesz z Quanshenga inną częstotliwość i radio zapisuje ją na "dwójce".