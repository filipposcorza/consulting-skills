"""
Calcolatore costo lavoro Italia — CCNL Commercio, 14 mensilità, 2026.
Da netto mensile target → RAL → costo azienda → costo/giornata.

Uso:
  python calcolo-italian-labor-costs.py --netto 2000
  python calcolo-italian-labor-costs.py --lordo 3300
"""

# ── Parametri ──────────────────────────────────────────────────
MENSILITA = 14
INPS_DIP = 0.0919
INPS_DITTA = 0.30      # range tipico 0.29-0.33
TFR = 1 / 13.5         # 7.407%
INAIL = 0.015          # variabile per ATECO
ADD_REG = 0.0203       # Liguria; esente < 15k
ADD_COM = 0.006        # Arenzano; varia per comune

SCAGLIONI = [(0, 28000, 0.23), (28001, 50000, 0.35), (50001, 1e9, 0.43)]

# ── Detrazione lavoro dipendente ───────────────────────────────
def detrazione_lavoro(rc):
    if rc <= 15000:
        return max(1955 - 1955 * rc / 15000, 690)
    elif rc <= 28000:
        return 1955 + 1190 * (28000 - rc) / 13000
    elif rc <= 50000:
        return 1955 * (50000 - rc) / 22000
    return 0

# ── Calcolo RAL -> dettaglio ───────────────────────────────────
def calcola(RAL):
    mg = RAL / MENSILITA                       # mensile lordo
    inps_a = RAL * INPS_DIP                     # INPS annuo
    inps_m = mg * INPS_DIP                      # INPS mensile
    imp_irpef = RAL - inps_a                    # imponibile IRPEF

    # IRPEF lorda
    irpef_l = 0
    resto = imp_irpef
    for lo, hi, al in SCAGLIONI:
        if resto <= 0:
            break
        q = min(resto, hi - lo)
        irpef_l += q * al
        resto -= q

    detraz = detrazione_lavoro(RAL)
    irpef_n = max(irpef_l - detraz, 0)

    # Aliquota marginale per extra
    aliq_marg = 0.43
    if imp_irpef <= 28000:
        aliq_marg = 0.23
    elif imp_irpef <= 50000:
        aliq_marg = 0.35

    # Addizionali
    add_reg = max(0, imp_irpef * ADD_REG) if imp_irpef > 15000 else 0
    add_com = imp_irpef * ADD_COM
    add_tot = add_reg + add_com

    # Netto 12 mesi regolari (detrazioni distribuite su 12)
    rateo_irpef = irpef_n / 12
    rateo_add = add_tot / 12
    netto_reg = mg - inps_m - rateo_irpef - rateo_add

    # Netto 13a e 14a (senza detrazioni, aliquota marginale piena)
    extra_imp = mg - inps_m
    irpef_extra = extra_imp * aliq_marg
    add_extra = extra_imp * (ADD_REG + ADD_COM)
    netto_extra = mg - inps_m - irpef_extra - add_extra

    netto_annuo = netto_reg * 12 + netto_extra * 2

    # Costo azienda
    costo = RAL * (1 + INPS_DITTA + TFR + INAIL)

    # Giornate effettive
    g_5 = 365 - 104 - 26 - 10    # 5gg/sett: 261 - ferie - festività
    g_6 = 365 - 52 - 26 - 11     # 6gg/sett: 313 - ferie - festività

    return {
        'RAL': RAL,
        'mensile_gross': round(mg, 2),
        'inps_annuo': round(inps_a, 2),
        'irpef_lorda': round(irpef_l, 2),
        'detraz': round(detraz, 2),
        'irpef_netta': round(irpef_n, 2),
        'add_tot': round(add_tot, 2),
        'netto_reg': round(netto_reg, 2),
        'netto_13a': round(netto_extra, 2),
        'netto_14a': round(netto_extra, 2),
        'netto_annuo': round(netto_annuo, 2),
        'costo_azienda': round(costo, 2),
        'costo_giorno_5gg': round(costo / g_5, 0),
        'costo_giorno_6gg': round(costo / g_6, 0),
        'aliquota_marginale': aliq_marg,
    }

# ── Reverse: netto target -> RAL ──────────────────────────────
def da_netto_a_RAL(netto_target):
    best = None
    for RAL in range(25000, 60000):
        r = calcola(RAL)
        diff = abs(r['netto_reg'] - netto_target)
        if best is None or diff < best['diff']:
            best = {'diff': diff, **r}
    return best

# ── CLI ────────────────────────────────────────────────────────
if __name__ == '__main__':
    import sys

    # Parse args
    netto = None
    lordo = None
    for i, a in enumerate(sys.argv[1:]):
        if a == '--netto':
            netto = float(sys.argv[i+2])
        elif a == '--lordo':
            lordo = float(sys.argv[i+2])

    if netto:
        r = da_netto_a_RAL(netto)
        print(f"NETTO TARGET: {netto}€/mese")
    elif lordo:
        # lordo mensile -> RAL
        RAL = lordo * MENSILITA
        r = calcola(RAL)
        print(f"LORDO TARGET: {lordo}€/mese")
        print(f"RAL = {lordo} × {MENSILITA} = {RAL:,}€")
    else:
        # Default: mostra tabella comparativa
        for netto in [1700, 1800, 1900, 2000, 2100, 2200, 2500]:
            r = da_netto_a_RAL(netto)
            print(f"Netto {netto:>5}€ | RAL {r['RAL']:>6,}€ | Costo az. {r['costo_azienda']:>8,.0f}€ | "
                  f"5gg {r['costo_giorno_5gg']:>3.0f}€/gg | 6gg {r['costo_giorno_6gg']:>3.0f}€/gg")
        sys.exit(0)

    print(f"  RAL (14 mens.)          {r['RAL']:>8,}€")
    print(f"  Mensile lordo           {r['mensile_gross']:>8.2f}€")
    print(f"  INPS dip. annuo         {r['inps_annuo']:>8,}€")
    print(f"  IRPEF netta             {r['irpef_netta']:>8,}€")
    print(f"  Addizionali totali       {r['add_tot']:>8,}€")
    print(f"  ─────────────────────────────────")
    print(f"  Netto 12 mesi           {r['netto_reg']:>8.2f}€/mese")
    print(f"  Netto 13a               {r['netto_13a']:>8.2f}€")
    print(f"  Netto 14a               {r['netto_14a']:>8.2f}€")
    print(f"  Netto annuo totale      {r['netto_annuo']:>8,}€")
    print()
    print(f"  COSTO AZIENDA            {r['costo_azienda']:>8,.0f}€")
    print(f"  Costo/giornata 5gg/set   {r['costo_giorno_5gg']:>8,.0f}€")
    print(f"  Costo/giornata 6gg/set   {r['costo_giorno_6gg']:>8,.0f}€")