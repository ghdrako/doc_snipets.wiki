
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

Przyklad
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


Przyklad z jinja template
```
mój_projekt/
├── main.py
└── templates/
    ├── index.html        (Główna, pełna strona)
    └── partials/
        └── results.html  (Tylko fragment z wynikami)
```
templates/index.html
```
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Wyszukiwarka htmx</title>
    <script src="https://unpkg.com/htmx.org@1.9.12"></script>
</head>
<body style="font-family: sans-serif; padding: 20px;">
    <h2>Wyszukiwarka filmów (Jinja2)</h2>
    
    <input type="text" 
           name="q"
           placeholder="Zacznij wpisywać tytuł..." 
           hx-get="/search" 
           hx-trigger="keyup changed delay:300ms" 
           hx-target="#wyniki">
           
    <ul id="wyniki">
        <!-- Zostawiamy puste. Htmx wklei tutaj zawartość z results.html -->
    </ul>
</body>
</html>
```
templates/partials/results.html
```
{% if not q %}
    <!-- Jeśli zapytanie jest puste, nie wyświetlamy nic (czyści listę) -->
{% elif znalezione %}
    <!-- Jeśli znaleziono filmy, pętla generuje tagi <li> -->
    {% for film in znalezione %}
        <li>{{ film }}</li>
    {% endfor %}
{% else %}
    <!-- Jeśli wpisano tekst, ale nic nie znaleziono -->
    <li><i>Brak wyników dla hasła "{{ q }}"</i></li>
{% endif %}
```
main.py
```python
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Konfiguracja Jinja2 - wskazujemy folder z szablonami
templates = Jinja2Templates(directory="templates")

MOVIES = [
    "Matrix", "Mroczny Rycerz", "Incepcja", 
    "Interstellar", "Władca Pierścieni", "Gladiator", "Gwiezdne Wojny"
]

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # Zwracamy pełną stronę
    return templates.TemplateResponse(
        "index.html", 
        {"request": request}
    )

@app.get("/search", response_class=HTMLResponse)
async def search(request: Request, q: str = ""):
    # Logika wyszukiwania
    if not q:
        znalezione = []
    else:
        znalezione = [m for m in MOVIES if q.lower() in m.lower()]
    
    # Zwracamy TYLKO MAŁY FRAGMENT (partial) z odpowiednimi zmiennymi
    return templates.TemplateResponse(
        "partials/results.html", 
        {"request": request, "q": q, "znalezione": znalezione}
    )
```