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

```
CREATE TABLE articles (
    id serial PRIMARY KEY,
    title text,
    content text,
    document_tsv tsvector
    GENERATED ALWAYS AS (to_tsvector('polish', coalesce(title, '') || ' ' || coalesce(content, ''))) STORED
);
CREATE INDEX idx_articles_document_tsv ON articles USING GIN(document_tsv);
SELECT *
FROM articles
WHERE document_tsvv @@ plainto_tsquery('polish', 'szukana fraza');
```



##### Rozwiazanie z triggerem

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

Overall, full-text search in Postgres works as follows:
1. Tokenization:The original text data, usually referred to as a document, is parsed into tokens, which are smaller text components such as words or phrases. For instance, the sentence “5 explorers are travelling” is tokenized into: “5,” “explorers,” “are,” and “travelling.”
2. Normalization: The database converts tokens into lexemes, which are the basic units of meaning in a language. During normalization, Postgres removes case sensitivity, stems tokens to their root forms, and removes stop words such as articles or prepositions. For example, after normalizing the four tokens from the previous step, the database can produce the following three lexemes: “5,” “explor,” and “travel.” The token “travelling” is stemmed to its root form, “travel,” and “explorers” is converted to the lexeme “explor.” The token “are” is removed because it is a stop word with no significant meaning. The token “5” remains unchanged.
3. Storing and indexing: The lexemes are stored in the database to avoid repeating the tokenization and normalization steps. Postgres provides a special data type called tsvector, specifically designed to store lexemes. Additionally, lexemes can be indexed to improve the performance of full-text search queries.
4. Searching

#### Tokenization and normalization
