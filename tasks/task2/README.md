Flaga znajduje się w pliku `secret.py`, który celowo nie został załączony.

Program `service.py` jest uruchomiony na serwerze. Można z nim pogadać używając
programu `netcat`, o tak: `nc 3.120.130.198 2000`.

W pliku `solution.py` znajduje się przykładowy kod, który rozmawia z tym
serwerem z poziomu kodu Pythona. Do działania wymaga on zainstalowania pakietu
[pwntools](https://docs.pwntools.com/en/stable/).
