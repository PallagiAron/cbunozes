# Használati útmutató

Ez az útmutató bemutatja, hogyan telepítsd és használd a Projekt Feladatkövető asztali alkalmazást.

## Rendszerkövetelmények
- Windows 10 vagy újabb
- MySQL szerver (pl. MySQL 8.0)
- Python 3.10 vagy újabb
- Szükséges Python-csomagok: `customtkinter`, `mysql-connector-python`, `tkcalendar`

## Telepítés
1. Ellenőrizd, hogy a Python telepítve van és a `python` parancs elérhető a parancssorból.
2. Navigálj a projekt könyvtárába.
3. Telepítsd a követelményeket:
   ```bash
   pip install -r requirements.txt
   ```
4. Hozd létre az adatbázist és a táblákat a MySQL-ben:
   ```sql
   source schema.sql;
   source seed_data.sql;
   ```
5. Szerkeszd a `config.ini` fájlt a saját MySQL felhasználóddal és jelszavaddal.

## Alkalmazás indítása
A projekt mappájában futtasd:
```bash
python main.py
```

## Az alkalmazás használata

### Projektek kezelése
- A bal oldali panelen jelennek meg a projektek.
- `Új projekt`: új projekt létrehozása.
- `Szerkeszt`: kiválasztott projekt módosítása.
- `Törlés`: kiválasztott projekt törlése (a hozzá tartozó feladatok is törlődnek).

### Feladatok kezelése
- A középső panelben jelenik meg a feladatlista.
- A feladatok szűréséhez válassz projektet, státuszt vagy felelőst.
- A keresősáv balról jobbra szűr a feladatcímre és leírásra.
- Kattints egy feladatra a részletek megjelenítéséhez.
- A jobb oldali panelen módosíthatod a feladatot, vagy létrehozhatsz újat.
- Új feladatot a `Új feladat` gombbal külön ablakban adhatsz hozzá.

### Feladat mentése
- Adj meg címet, leírást, határidőt, státuszt, projektet és felelőst.
- Kattints a `Mentés` gombra.
- A `Új feladat` gomb törli a szerkesztési mezőket és új rekord felvételére készít.

### Feladat törlése
- Válassz ki egy feladatot a listából.
- Kattints a `Törlés` gombra.

### Riport
- A jobb alsó panelen megjelenik a feladatok száma állapotonként.

## Hibaelhárítás
- Ha nem indul az alkalmazás, ellenőrizd a `config.ini` MySQL beállításait.
- Győződj meg róla, hogy létrehoztad a `project_tracker` adatbázist a `schema.sql` és `seed_data.sql` futtatása után.

## AI beszélgetés napló
A fejlesztési beszélgetés naplója a `beszelgetes.pdf` fájlban található.
- Ha hiányoznak Python csomagok, telepítsd újra a `requirements.txt` fájlból.
