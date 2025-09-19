PostgreSQL umożliwia przechowywanie danych w formacie binarnym dowolnego typu, na przykład obrazów lub plików PDF.

Trzeba zadać sobie pytanie, czy pliki binarne mają swoje miejsce w relacyjnej bazie danych. Są one zazwyczaj znacznie większe niż dane tradycyjne. Ich objętość może zatem stać się ogromna, a tym bardziej, jeśli pliki binarne zostaną zmodyfikowane, ponieważ sposób działania PostgreSQL będzie miał tendencję do ich duplikowania. Będzie to miało wpływ na fragmentację, liczbę logów, rozmiar kopii zapasowych i wszelkie operacje konserwacyjne. Interesujące jest przechowywanie w bazie danych danych, które będą wymagały przeszukania, a rzadko przeszukujemy duże pliki binarne. Ogólnie rzecz biorąc, większość danych binarnych, które chcielibyśmy powierzyć bazie danych, można przechowywać w tradycyjny sposób, a PostgreSQL zawiera jedynie ścieżkę lub adres URL do pliku.

PostgreSQL oferuje wybór pomiędzy dwiema metodami zarządzania danymi binarnymi:
* bytea: typ jak każdy inny;
* Large Object: osobne obiekty, którymi można zarządzać niezależnie od tabel.

