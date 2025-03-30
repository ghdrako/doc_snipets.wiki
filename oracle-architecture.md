### System Global Area (SGA)
* Shared Pool – przechowuje buforowane instrukcje SQL i struktury kontrolne.
* Database Buffer Cache – buforuje bloki danych przed zapisaniem na dysk.
* Redo Log Buffer – przechowuje informacje o zmianach przed zapisaniem w plikach Redo Log.
* Large Pool, Java Pool, Streams Pool – dodatkowe bufory dla specjalnych funkcji.

### Process Global Area (PGA)

### Procesy tła (Background Processes)
* DBWR (Database Writer) – zapisuje zmodyfikowane bloki danych z bufora do plików bazy danych.
* LGWR (Log Writer) – zapisuje dane z Redo Log Buffer do plików dziennika odzyskiwania.
* CKPT (Checkpoint) – oznacza moment zapisu danych do plików bazy.
* SMON (System Monitor) – przywraca bazę po awarii.
* PMON (Process Monitor) – zarządza uszkodzonymi procesami użytkowników.

### Struktura fizyczna
* Pliki danych (Data Files) – przechowują rzeczywiste dane tabel i indeksów.
* Pliki dziennika powtórzeń (Redo Log Files) – zapisują informacje o transakcjach dla możliwości odtworzenia po awarii.
* Pliki kontrolne (Control Files) – zawierają metadane o strukturze bazy.


The files associated with an instance are simply 
* Parameter files: These files tell the Oracle instance where to find the control files, and they also specify certain initialization parameters that define how big certain memory structures are, and so on. We will investigate the two options available for storing database parameter files.
* Trace files: These are diagnostic files created by a server process, generally in response to some exceptional error condition.
* Alert files: These are similar to trace files, but they contain information about “expected” events, and they also alert the DBA in a single, centralized file of many database events.

The files that make up the database are 
* Datafiles: These are for the database; they hold your tables, indexes, and all other data segment types.
* Temp files: These are used for disk-based sorts and temporary storage.
* Control files: These tell you where the datafiles, temp files, and redo log files are, as well as other relevant metadata about their state. They also contain backup information maintained by RMAN (Recovery Manager, the backup and recovery tool).
* Redo log files: These are your transaction logs.
* Password files: These are used to authenticate users performing administrative activities over the network. We will not discuss these files in any great detail. These files are required if you want to connect remotely (over the network) as the SYS user to an instance. These files are required in a Data Guard configuration (primary and standby database).


### Struktura logiczna
* Bloki danych (Data Blocks) – najmniejsze jednostki przechowywania.
* Ekstenty (Extents) – grupy bloków danych.
* Segmenty (Segments) – składają się z extentów i przechowują dane tabel lub indeksów.
* Tablespace – logiczna jednostka zarządzania danymi, która grupuje segmenty.

