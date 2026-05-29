-- Minta adatok az új adatbázis szerkezethez
USE project_tracker;

-- Statuszok
INSERT INTO statusok (id, name) VALUES
	(1, 'Kész'),
	(2, 'Folyamatban'),
	(3, 'Kezdésre vár');

-- Projektek
INSERT INTO projektek (id, name, description, start_date, due_date) VALUES
	(1, 'CRM rendszer fejlesztés', 'Ügyfélkapcsolati rendszer fejlesztése és bevezetése', '2026-05-01', '2026-07-01'),
	(2, 'Webshop redesign', 'Webáruház arculatának és funkcióinak újratervezése', '2026-06-01', '2026-08-15'),
	(3, 'Mobil app fejlesztés', 'Android/iOS alkalmazás fejlesztése belső használatra', '2026-04-10', '2026-09-30');

-- Feladatok
INSERT INTO feladatok (id, title, description, due_date, status_id, project_id) VALUES
	(1, 'Backend API fejlesztés', 'REST API végpontok implementálása', '2026-06-10', 2, 1),
	(2, 'UI tervezés', 'Felhasználói felület wireframe készítése', '2026-06-05', 3, 2),
	(3, 'Tesztelés', 'Funkcionális tesztek írása és futtatása', '2026-07-15', 1, 1),
	(4, 'Mobil app prototípus', 'Első működő prototípus elkészítése', '2026-05-30', 2, 3);
