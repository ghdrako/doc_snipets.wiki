SCEP(Simple Certificate Enrollment Protocol) - protokół służący do automatycznego uzyskiwania i odnawiania certyfikatów cyfrowych, np. certyfikatów X.509 wykorzystywanych do uwierzytelniania urządzeń i połączeń TLS.

SCEP automatyzuje proces uzyskiwania i odnawiania certyfikatów cyfrowych, dzięki czemu nie trzeba ręcznie generować i instalować każdego certyfikatu.


Jak działa SCEP?
* Urządzenie lub serwer wysyła żądanie certyfikatu do serwera SCEP.
* Serwer przekazuje żądanie do urzędu certyfikacji (CA).
* Certyfikat zostaje wydany i pobrany przez klienta.
* Klient wykorzystuje go do uwierzytelniania, np. w sieci VPN lub Wi-Fi.

SCEP jest stosowany m.in. w systemach MDM, takich jak Microsoft Intune, oraz w infrastrukturze PKI.

Ważne: SCEP nie jest tym samym co mTLS. SCEP pomaga uzyskać certyfikat, natomiast mTLS wykorzystuje certyfikaty obu stron do wzajemnego uwierzytelniania połączenia.