# Projekt Feladatkövető Asztali Alkalmazás

Ez a projekt egy modern Python/CustomTkinter alapú feladatkövető alkalmazás MySQL adatbázissal.

## Főbb funkciók
- Projektek és feladatok kezelése
- CRUD műveletek projektekre és feladatokra
- Feladatok hozzárendelése projektekhez és tagokhoz
- Szűrés állapot, projekt, felelős és keresés alapján
- Egyszerű riport feladatok száma szerint státuszban
- Dátumválasztó naptár widget minden dátummezőhöz
- Új feladat külön ablakban hozható létre

## Követelmények
- Python 3.10+
- MySQL szerver
- `mysql-connector-python`
- `customtkinter`
- `tkcalendar`

## Telepítés és indítás
1. Hozd létre a `project_tracker` adatbázist a `schema.sql` segítségével:
   ```sql
   source schema.sql;
   ```
2. Töltsd be a mintaadatokat:
   ```sql
   source seed_data.sql;
   ```
3. Szerkeszd a `config.ini` fájlt a MySQL adataiddal.
4. Telepítsd a Python-csomagokat:
   ```bash
   pip install -r requirements.txt
   ```
5. Indítsd az alkalmazást:
   ```bash
   python main.py
   ```

## Konfiguráció
A `config.ini` tartalmazza a MySQL kapcsolati beállításokat. Frissítsd a gazdagépnevet, felhasználót és jelszót.

## Futtatható `.exe` készítése
A projekt csomagolható PyInstallerrel:
```bash
pyinstaller --onefile --name project_tracker main.py
```

## Használati útmutató
A részletes használati utasítás megtalálható a `hasznalati_utmutato.md` fájlban.

## Megjegyzés
- A `main.py` fő fájl az alkalmazás GUI-ját és logikáját tartalmazza.
- Az adatbázis szerkezet a `schema.sql`, a mintaadatok a `seed_data.sql` fájlban találhatók.
- Az AI beszélgetés naplója a `beszelgetes.pdf` fájlban található.
