* https://developer.mozilla.org/en-US/docs/Web/HTTP/Status
* https://developer.mozilla.org/en-US/docs/Web/HTML?retiredLocale=pl
* [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
* [RFC 9111 HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111)
* [RFC 9112 Authentication Service](https://www.rfc-editor.org/rfc/rfc9112)
* [RFC 9113 HTTP/2](https://www.rfc-editor.org/rfc/rfc9113)
* [RFC 9114 HTTP/3 Quic](https://www.rfc-editor.org/rfc/rfc9114)

### Headers
* ``Host`` - only reqired header ``Host: example.com``
* ``User-Agent`` - name and version your browser ``User-Agent: curl 7.0.2``
* ``Authorization`` ex password or API token  ex ``Authorization: Basic <Base64 encoding user:password>``
* ``Cookie`` ex ``Cookie: user:test``
* ``Cache-Control``
* ``If-Modified-Since`` - only send if resource modified after this time
* ``Accept`` - MIME type you want to resposnes be ``Accept: image/png``
* ``Content-Type`` - MIME type of request body ex ``application/json`` ``Content-Type: application/json``
* ``Content-Encoding`` - 
* ``Accept-Encoding`` to ``gzip`` and then you might get back a compressed response. ``Accept-Encoding: gzip`` - preferowane rodzaje kompresji zawartości
* ``Accept-Language`` - ex ``Accept-Language: fr-CA`` to get response in French - preferowane języki klienta
* ``Connection`` - ``close`` or ``keep-alive`` to keep connection open - informuje, czy połączenie ma być utrzymane po wysłaniu odpowiedzi