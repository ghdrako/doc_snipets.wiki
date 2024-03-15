* https://alexandrehtrb.github.io/posts/2024/03/http2-and-http3-explained/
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
* ``Accept`` - MIME type you want to resposnes be ``Accept: image/png`` określa preferowane typy zawartości, które klient jest w stanie zaakceptować
* ``Content-Type`` - MIME type of request body ex ``application/json`` ``Content-Type: application/json``
* ``Content-Encoding`` - 
* ``Accept-Encoding`` to ``gzip`` and then you might get back a compressed response. ``Accept-Encoding: gzip``
* ``Accept-Language`` - ex ``Accept-Language: fr-CA`` to get response in French
* ``Connection`` - ``close`` or ``keep-alive`` to keep connection open

### response code
* [Informational responses](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#information_responses) (100 – 199)
* [Successful responses](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#successful_responses) (200 – 299)
* [Redirection messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#redirection_messages) (300 – 399)
* [Client error responses](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#client_error_responses) (400 – 499)
* [Server error responses](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#server_error_responses) (500 – 599)