Pełnotekstowe przeszukiwanie (Full Text Search) jest wbudowaną funkcjonalnością PostgreSQL.
Od wersji PostgreSQL 8.3, dostępne są natywnie:
* tsvector – typ danych do reprezentacji przeszukiwanego tekstu
* tsquery – typ zapytań wyszukujących
* Funkcje: to_tsvector, to_tsquery, plainto_tsquery, ts_rank, ts_headline itd.
* Indeksy GIN/GiST – dla przyspieszenia zapytań
* Obsługa wielu języków (np. 'english', 'polish')
```
SELECT to_tsvector('polish', 'To jest przykładowy tekst do wyszukania');
```
#### Wyszukiwanie na zywo
```
SELECT *
FROM articles
WHERE to_tsvector('polish', content) @@ plainto_tsquery('polish', 'szukana fraza');
```
#### Wyszukiwanie w dedykowanej zaindeksowanej kolumnie
* Dodaj kolumnę:
```
ALTER TABLE articles ADD COLUMN content_tsv tsvector;
```
* Wypełnij ją:
```
UPDATE articles
SET content_tsv = to_tsvector('polish', content);
```
* Dodaj indeks GIN (bardzo przyspiesza zapytania):
```
CREATE INDEX idx_articles_content_tsv ON articles USING GIN(content_tsv);
```
*  Dodaj trigger, żeby pole content_tsv było zawsze aktualne:
```
CREATE FUNCTION update_content_tsv() RETURNS trigger AS $$
BEGIN
  NEW.content_tsv := to_tsvector('polish', NEW.content);
  RETURN NEW;
END
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_update_content_tsv
BEFORE INSERT OR UPDATE ON articles
FOR EACH ROW EXECUTE FUNCTION update_content_tsv();
```
* Wyszukiwanie:
```
SELECT *
FROM articles
WHERE content_tsv @@ plainto_tsquery('polish', 'szukana fraza');
```
