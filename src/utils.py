"""Funciones comunes: parseo de hosts, agrupación por campaña y features."""
import math
import re
from urllib.parse import urlparse

import tldextract

# Sin descargas de red: usa la copia de la Public Suffix List incluida en el paquete.
_EXT = tldextract.TLDExtract(suffix_list_urls=())

# Marcas peruanas específicas: coincidencia por subcadena
MARCAS_PE_FUERTES = ["viabcp", "interbank", "pagoefectivo", "banbif", "sunat",
                     "sunarp", "reniec", "essalud", "indecopi", "serpost"]
# Marcas cortas: solo como palabra completa (evita "plin" dentro de "vviplinkk")
MARCAS_PE_CORTAS = ["bcp", "yape", "plin", "olva"]
# Multinacionales: solo cuentan si hay otra señal de Perú en el host
MARCAS_MULTINACIONALES = ["bbva", "scotiabank"]

# Señales muy peruanas: permiten aceptar una marca corta aunque vaya pegada a otras letras
SENALES_PE = ["zonasegura", "zona-segura", "zonabcp", "peru", "reactiva"]

MARCAS_PE = MARCAS_PE_FUERTES + MARCAS_PE_CORTAS + MARCAS_MULTINACIONALES

# Hostings gratuitos donde miles de sitios comparten dominio registrado.
HOSTING_COMPARTIDO = {"pages.dev", "vercel.app", "github.io", "blogspot.com",
                      "weebly.com", "netlify.app", "workers.dev", "framer.app",
                      "lovable.app", "square.site", "backblazeb2.com",
                      "glitch.me", "web.app", "firebaseapp.com", "repl.co",
                      "000webhostapp.com", "pantheonsite.io", "duckdns.org",
                      "herokuapp.com", "azurewebsites.net", "surge.sh"}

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
    palabras = [t for t in re.split(r"[^a-z]+", h) if t]
    if any(m in h for m in MARCAS_PE_FUERTES):
        return True
    if any(m in palabras for m in MARCAS_PE_CORTAS):
        return True
    if any(m in h for m in MARCAS_MULTINACIONALES):
        return h.endswith(".pe") or "peru" in h or "pe" in palabras
    if any(m in h for m in MARCAS_PE_CORTAS) and any(s in h for s in SENALES_PE):
        return True
    return False

def entropia(s: str) -> float:
    if not s:
        return 0.0
    return -sum((s.count(c) / len(s)) * math.log2(s.count(c) / len(s)) for c in set(s))


def es_ip(h: str) -> int:
    return int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", h)))


def features_host(h: str) -> dict:
    """Features calculadas SOLO sobre el hostname (decisión D-001 en docs/DECISIONES.md)."""
    h = h[4:] if h.startswith("www.") else h   # D-007: quitar www. para no filtrar la etiqueta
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
    }
