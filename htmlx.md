
* https://four.htmx.org/announcements/2026-08-28-htmx-4.0.0-is-released
* https://semaphoreci.com/blog/htmx-react
* https://www.builder.io/blog/htmx-vs-react

Python:
* https://github.com/marty331/fasthtmx

* https://hypermedia.systems/book/part/htmx/
* https://github.com/bigskysoftware/hypermedia-systems 
* https://github.com/lassebomh/htmx-playground
* https://htmx.org/essays/hypermedia-clients/
* https://github.com/paveldedik/ludic framwork with htmlx

Popularne polaczenie z pythonem dla niewielkich projektow, zeby nie trzeba bylo projektowac interfejsow w json miedzy frontend a backend jak w React. Wszystko jest w kodzie Pythona.
```python
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

# Nasza "baza danych"
MOVIES = [
    "Matrix", "Mroczny Rycerz", "Incepcja", 
    "Interstellar", "Władca Pierścieni", "Gladiator", "Gwiezdne Wojny"
]

# 1. Główny widok zwracający stronę HTML
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://unpkg.com/htmx.org@1.9.12"></script>
    </head>
    <body style="font-family: sans-serif; padding: 20px;">
        <h2>Wyszukiwarka filmów (htmx + Python)</h2>
        
        <!-- Magia htmx w jednym tagu input: -->
        <input type="text" 
               name="q"
               placeholder="Zacznij wpisywać tytuł..." 
               hx-get="/search" 
               hx-trigger="keyup changed delay:300ms" 
               hx-target="#wyniki">
               
        <ul id="wyniki">
            <!-- Tutaj htmx dynamicznie wklei wyniki z serwera -->
        </ul>
    </body>
    </html>
    """

# 2. Endpoint wyszukiwania (zwraca HTML, NIE JSON!)
@app.get("/search", response_class=HTMLResponse)
def search(q: str = ""):
    if not q:
        return "" # Jeśli pole jest puste, zwracamy pusty string, żeby wyczyścić listę
        
    # Szukamy filmów pasujących do zapytania
    znalezione = [m for m in MOVIES if q.lower() in m.lower()]
    
    if not znalezione:
        return "<li><i>Brak wyników</i></li>"
        
    # Python generuje i zwraca gotowe elementy <li> HTML
    html_wynik = ""
    for film in znalezione:
        html_wynik += f"<li>{film}</li>"
        
    return html_wynik
```