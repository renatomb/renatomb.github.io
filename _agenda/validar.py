"""Verifica os registros antes do commit. Executar com Python 3.9+."""
import json
import re
import sys
import unicodedata
from datetime import date, time
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = set("id name edition summary organizer categories start end zone country mode site registration admission status sources verified tickets calls".split())
OPTIONAL = set("start_time end_time region city venue address language register registration_open registration_close field_states".split())
ENUMS = {
    "mode": ["Presencial", "Online", "Híbrida"],
    "admission": ["Gratuita", "Parcialmente gratuita", "Paga", "Desconhecida", "Não divulgada"],
    "registration": ["Aberta", "Encerrada", "Prevista", "Dispensada", "Desconhecida", "Não divulgada"],
    "status": ["Confirmado", "Adiado", "Cancelado"],
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def url(value):
    link = urlsplit(value)
    require(link.scheme in ("https", "http") and link.hostname and not link.username and not link.password, "URL inválida")


def day(value):
    parsed = date.fromisoformat(value)
    require(parsed.isoformat() == value, "usar AAAA-MM-DD")
    return parsed


def validate(e, path):
    require(REQUIRED <= e.keys() <= REQUIRED | OPTIONAL, "campos ausentes ou desconhecidos")
    require(e["id"] == path.stem and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.stem), "ID inválido")
    for key in REQUIRED - {"categories", "sources", "tickets", "calls"}:
        require(isinstance(e[key], str) and e[key].strip(), f"valor inválido em {key}")
    for key, values in ENUMS.items():
        require(e[key] in values, key)
    for key in ("sources", "categories"):
        require(isinstance(e[key], list) and e[key] and all(isinstance(v, str) and v.strip() for v in e[key]), key)
    for value in [e["site"], *e["sources"]]:
        url(value)
    if "register" in e:
        url(e["register"])
    ZoneInfo(e["zone"])
    require(day(e["start"]) <= day(e["end"]), "fim anterior ao início")
    day(e["verified"])
    require((ROOT / "agenda" / e["start"][:4] / "index.html").exists(), "edição anual ausente")
    for key in ("start_time", "end_time"):
        if key in e:
            time.fromisoformat(e[key])
    for key in ("registration_open", "registration_close"):
        if key in e:
            day(e[key])
    if "registration_open" in e and "registration_close" in e:
        require(e["registration_open"] <= e["registration_close"], "intervalo de inscrição inválido")
    for key in ("tickets", "calls"):
        require(isinstance(e[key], list), key)
    for t in e["tickets"]:
        require(t["name"] and type(t["price"]) in (int, float) and 0 <= t["price"] < float("inf") and re.fullmatch("[A-Z]{3}", t["currency"]), "ingresso inválido")
        for key in ("from", "until"):
            if key in t:
                day(t[key])
        if "from" in t and "until" in t:
            require(t["from"] <= t["until"], "intervalo de lote inválido")
    for call in e["calls"]:
        require(call["name"], "chamada sem trilha")
        day(call["deadline"])
    for key, state in e.get("field_states", {}).items():
        require(key in REQUIRED | OPTIONAL and state in ("desconhecido", "nao_divulgado", "nao_aplicavel"), "estado de campo inválido")
        require(not e.get(key), f"campo com valor e estado simultâneos: {key}")


def normalized(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold()) if c.isalnum())


def main():
    seen = set()
    years = set()
    records = sorted((ROOT / "_data/agenda").glob("*.json"))
    require(records, "base vazia")
    for path in records:
        try:
            event = json.loads(path.read_text(encoding="utf-8"))
            validate(event, path)
            years.add(event["start"][:4])
            keys = {(event["start"][:4], normalized(event["name"]), normalized(event.get("city", ""))),
                    (event["start"], event["site"].rstrip("/"))}
            require(seen.isdisjoint(keys), "possível duplicidade de nome, cidade, ano ou URL e data")
            seen.update(keys)
        except (ValueError, TypeError, KeyError) as error:
            sys.exit(f"{path.name}: {error}")
    require(years == {p.parent.name for p in (ROOT / "agenda").glob("*/index.html")}, "edição vazia ou ausente")
    print(f"{len(records)} registros válidos.")


if __name__ == "__main__":
    main()
