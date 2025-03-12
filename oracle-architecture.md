System Global Area (SGA)
* Shared Pool – przechowuje buforowane instrukcje SQL i struktury kontrolne.
* Database Buffer Cache – buforuje bloki danych przed zapisaniem na dysk.
* Redo Log Buffer – przechowuje informacje o zmianach przed zapisaniem w plikach Redo Log.
* Large Pool, Java Pool, Streams Pool – dodatkowe bufory dla specjalnych funkcji.

Process Global Area (PGA)

Procesy tła (Background Processes)
* DBWR (Database Writer) – zapisuje zmodyfikowane bloki danych z bufora do plików bazy danych.
* LGWR (Log Writer) – zapisuje dane z Redo Log Buffer do plików dziennika odzyskiwania.
* CKPT (Checkpoint) – oznacza moment zapisu danych do plików bazy.
* SMON (System Monitor) – przywraca bazę po awarii.
* PMON (Process Monitor) – zarządza uszkodzonymi procesami użytkowników.

Struktura fizyczna
* Pliki danych (Data Files) – przechowują rzeczywiste dane tabel i indeksów.
* Pliki dziennika powtórzeń (Redo Log Files) – zapisują informacje o transakcjach dla możliwości odtworzenia po awarii.
* Pliki kontrolne (Control Files) – zawierają metadane o strukturze bazy.

Struktura logiczna
* Bloki danych (Data Blocks) – najmniejsze jednostki przechowywania.
* Ekstenty (Extents) – grupy bloków danych.
* Segmenty (Segments) – składają się z extentów i przechowują dane tabel lub indeksów.
* Tablespace – logiczna jednostka zarządzania danymi, która grupuje segmenty.

