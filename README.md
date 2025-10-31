# API pro digitální evidenci SPU

## Krátký popis

Tento repozitář obsahuje backendovou aplikaci v Pythonu (FastAPI), která slouží jako **mock server** pro API určené k digitální evidenci specifických poruch učení (SPU) ve školním prostředí. Cílem projektu je demonstrovat funkční endpointy, strukturu dat a poskytovat interaktivní dokumentaci pomocí **Swagger UI**.

Aplikace neukládá žádná reálná data do databáze — všechny odpovědi jsou pouze simulované (mockované). To umožňuje snadné testování a demonstraci API bez nutnosti provozu reálného systému.

---


## Klíčové vlastnosti

* **Mock API:** všechny endpointy definované v souboru `openapi.yaml` jsou implementovány v `spu_api.py` a vrací ukázková data.
* **Swagger dokumentace:** interaktivní dokumentace je automaticky generovaná a dostupná na endpointu `/api`.
* **Bez databáze:** aplikace neukládá žádná reálná data, pouze simuluje odpovědi pro účely testování a výuky.

---

## Požadavky na software

| Software | Doporučená verze  | Popis                              |
| -------- | ----------------- | ---------------------------------- |
| Python   | 3.11 nebo novější | Použitý programovací jazyk         |
| pip      | nejnovější        | Správce balíčků pro Python         |
| Git      | libovolná         | Volitelně pro klonování repozitáře |

---

## Návod ke spuštění

### 1. Klonování repozitáře

```bash
git clone <URL_TVÉHO_REPOZITÁŘE>
cd spu-evidence-api
```

### 2. Instalace závislostí

```bash
pip install -r requirements.txt
```

### 3. Spuštění aplikace

```bash
uvicorn spu_api:app --host 0.0.0.0 --port 8000
```

Server se spustí (ve výchozím nastavení) na adrese:

```
http://localhost:8000
```

---

## Popis API a dokumentace

Po spuštění aplikace je dostupná kompletní dokumentace API. Interaktivní Swagger UI naleznete na adrese:

```
http://localhost:8000/api
```

V prostředí Swagger UI můžete:

* procházet jednotlivé endpointy,
* zobrazit parametry a návratové hodnoty,
* testovat požadavky přímo z prohlížeče.

---

## Přehled endpointů

### Students (`/api/students`)

* **GET /api/students** — Vrátí seznam všech žáků.
* **POST /api/students** — Přidá nového žáka do evidence.

### Categories (`/api/categories`)

* **GET /api/categories** — Vrátí seznam dostupných kategorií doporučení (např. čas navíc, asistent pedagoga).
* **POST /api/categories** — Přidá novou kategorii doporučení.

### Recommendations (`/api/recommendations`)

* **GET /api/recommendations** — Vrátí seznam vydaných doporučení.
* **POST /api/recommendations** — Vytvoří nové doporučení pro konkrétního žáka.

### Documents (`/api/upload`)

* **POST /api/upload** — Nahraje dokument k žákovi (např. doporučení z PPP, zprávu SPC apod.).

### Health (`/api/health`)

* **GET /api/health** — Kontrola, že API běží správně.

---

## Struktura projektu

```
├─ spu_api.py
├─ openapi.yaml
├─ README.md
```

---

## Závěr

Projekt **API pro digitální evidenci SPU** slouží jako výukový a demonstrační příklad pro studenty středních škol a vývojáře, kteří se učí tvořit REST API a dokumentaci podle specifikace OpenAPI.
Aplikace nabízí přehlednou architekturu a ukazuje, jak může škola digitalizovat proces evidence podpůrných opatření pro žáky se specifickými poruchami učení.
