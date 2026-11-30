"""Funciones comunes: parseo de hosts, agrupación por campaña y features."""
import math
import re
from urllib.parse import urlparse

import tldextract

# Sin descargas de red: usa la copia de la Public Suffix List incluida en el paquete.
_EXT = tldextract.TLDExtract(suffix_list_urls=())

# Marcas peruanas para DEFINIR el subconjunto candidato (no se usan como feature del modelo).
MARCAS_PE = ["viabcp", "bcp", "interbank", "bbva", "scotiabank", "banbif", "yape",
             "plin", "sunat", "sunarp", "reniec", "essalud", "pagoefectivo",
             "indecopi", "serpost", "olva"]

# Hostings gratuitos donde miles de sitios comparten dominio registrado.
HOSTING_COMPARTIDO = {"pages.dev", "vercel.app", "github.io", "blogspot.com",
                      "weebly.com", "netlify.app", "workers.dev", "framer.app",
                      "lovable.app", "square.site", "backblazeb2.com"}

TLD_RIESGO = {"top", "xyz", "sbs", "cfd", "click", "live", "homes", "shop", "lol",
              "icu", "buzz", "cyou", "rest", "work", "tk", "ml", "ga", "cf", "gq"}

PALABRAS = ["login", "secure", "verify", "account", "update", "signin", "bank",
            "pay", "wallet", "support", "appeal", "help", "oferta"]


def host(url: str) -> str:
    """Devuelve el hostname en minúsculas, o '' si no se puede parsear."""
    try:
        u = url.strip()
        return (urlparse(u if "://" in u else "http://" + u).hostname or "").lower()
    except ValueError:
        return ""


def dominio_registrado(h: str) -> str:
    return _EXT(h).registered_domain or h


def grupo(h: str) -> str:
    """Clave de campaña para dividir train/test SIN fuga de datos.
    Dominio normal -> su dominio registrado.
    Hosting compartido -> primer token del subdominio (dígitos -> 0) + dominio.
    """
    dr = dominio_registrado(h)
    if dr in HOSTING_COMPARTIDO:
        sub = h[: -len(dr)].rstrip(".")
        primera = sub.split(".")[-1] if sub else ""
        token = re.sub(r"\d+", "0", re.split(r"[-_]", primera)[0])
        return f"{token}@{dr}"
    return dr


def candidata_peru(h: str) -> bool:
    return h.endswith(".pe") or any(m in h for m in MARCAS_PE)


def entropia(s: str) -> float:
    if not s:
        return 0.0
    return -sum((s.count(c) / len(s)) * math.log2(s.count(c) / len(s)) for c in set(s))


def es_ip(h: str) -> int:
    return int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", h)))


def features_host(h: str) -> dict:
    """Features calculadas SOLO sobre el hostname (decisión D-001 en docs/DECISIONES.md)."""
    ext = _EXT(h)
    n_dig = sum(c.isdigit() for c in h)
    etiquetas = h.split(".")
    return {
        "len_host": len(h),
        "n_puntos": h.count("."),
        "n_guiones": h.count("-"),
        "n_digitos": n_dig,
        "ratio_digitos": n_dig / max(len(h), 1),
        "n_subdominios": len([x for x in ext.subdomain.split(".") if x]),
        "entropia": entropia(h),
        "es_ip": es_ip(h),
        "punycode": int("xn--" in h),
        "tld_riesgo": int(ext.suffix.split(".")[-1] in TLD_RIESGO),
        "hosting_compartido": int(ext.registered_domain in HOSTING_COMPARTIDO),
        "n_palabras_sospechosas": sum(p in h for p in PALABRAS),
        "etiqueta_mas_larga": max(len(x) for x in etiquetas),
        "empieza_www": int(h.startswith("www.")),
    }
