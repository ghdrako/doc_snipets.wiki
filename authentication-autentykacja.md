1. Samo hasło
2. Hasło + jednorazowy kod SMS
3. Hasło + powiadomienie PUSH z dopasowaniem numeru
4. Hasło + kod TOTP (aplikacja Authenticator)
5. Passkey synchronizowany w chmurze
6. Hasło + fizyczny klucz FIDO2/U2F
7. Passkey przypisany do telefonu lub komputera (bez synchronizacji)
8. Passkey na fizycznym kluczu bezpieczeństwa


ŹRÓDŁA:
* NIST: [pages.nist.gov/800…tml](https://www.pepper.pl/visit/comment/30098213/2114624)
* CISA: [cisa.gov/sit…pdf](https://www.pepper.pl/visit/comment/30098213/2114625)
* FIDO Alliance: [fidoalliance.org/pas…ys/](https://www.pepper.pl/visit/comment/30098213/934630)
* NCSC: [ncsc.gov.uk/pap…use](https://www.pepper.pl/visit/comment/30098213/2114626)

Ataki:
1. Phishing – jeśli wpiszesz hasło i kod na fałszywej stronie i przestępca ma jedno i drugie. Wtedy przestępca może automatem przez 30 sekund zalogować się na twoje konto na prawdziwej stronie. Z passkey to nie przejdzie, bo klucz rozpoznaje prawdziwą domenę i tylko na prawdziwej domenie można się nim zalogować.
2. Atak AiTM (Man in the middle) – ktoś może przechwycić hasło i kod w czasie rzeczywistym w locie i zalogować się na Twoje konto. Passkey jest powiązany z konkretną domeną, więc taki atak nie zadziała w ten sam sposób.
3. Kradzież sekretów TOTP (30sek. kodów ) – jeśli ktoś wykradnie dane z aplikacji uwierzytelniającej (w twoim przypadku google Authenticator) albo jej kopii zapasowej, może generować Twoje kody. Prywatnego klucza z (jak YubiKey czy Token2 ) nie da się wyeksportować ani skopiować.
4. Wycieki haseł – hasła wyciekają z baz danych serwisów. Przy używaniu passkey nie ma hasła do wykradzenia, serwis czy strona na której sie logujesz przechowuje tylko klucz publiczny, który dla atakującego jest bezużyteczny.
5. Socjotechnika – oszust może zadzwonić, podać się np za support i wyłudzić kod z Google Authenticator. Przy passkey nie masz żadnego kodu do podania. Nie ma co przekazać, no chyba że ktoś by się zdecydował wysłać klucz razem pinem kurierem do atakującego, ale raczej czerwona lampka by się zapaliła.
6. Malware - wykraść aktywną sesję z przeglądarki