# Konfiguration fuer hmicrawler.py.
#
# Vorlage: nach config.py kopieren (liegt neben hmicrawler.py) und den Wert eintragen.
# config.py steht in .gitignore und gehoert NICHT ins Git.
#
# Benutzername und Passwort werden beim Aufruf uebergeben (--user, --password).

# Wert des Formularfelds "Token" aus dem Login-Formular des HMI (POST /FormLogin).
# Ablesen: im Browser die Login-Seite des HMI oeffnen, Entwicklertools (F12) ->
# Netzwerk, anmelden, die Anfrage "FormLogin" anklicken -> Formulardaten -> Token.
snitoken = 'token-aus-dem-login-formular'
