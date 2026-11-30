# Italian Labor Costs — Calcolo Assunzioni Italia

Full workflow from the former `italian-labor-costs` skill.

## When to use

The user asks: how much does it cost to hire someone in Italy given a net/lord monthly salary. Or needs to model labor costs in an Italian PMI.

## Workflow

### 1. Clarify "fisso mensile"
- **Lordo mensile** (pre-tax base) → RAL = lordo × mensilità (usually 14)
- **Netto mensile** (in pocket) → iterate to find RAL

### 2. Default parameters (CCNL Commercio 2026)

| Parametro | Valore | Note |
|---|---|---|
| Mensilità | 14 | 12 + 13ª + 14ª |
| INPS dipendente | 9,19% | IVS aliquota |
| INPS ditta | ~30% | Varia 29-33% |
| TFR | 1/13.5 = 7,41% | Accantonamento |
| INAIL | ~1,5% | Variabile per ATECO |
| **Moltiplicatore RAL→costo** | **~1,389×** | RAL × (1 + 0,30 + 0,0741 + 0,015) |

### 3. IRPEF 2026 (scaglioni)

| Scaglione | Aliquota |
|---|---|
| 0 – 28.000€ | 23% |
| 28.001 – 50.000€ | 35% |
| Oltre 50.000€ | 43% |

### 4. Costo azienda totale

```python
costo_azienda = RAL × (1 + INPS_DITTA + TFR + INAIL)
```

### 5. Costo a giornata effettiva

| Scenario | Giorni/anno | Formula |
|---|---|---|
| 5gg/settimana | 225 | costo_azienda / 225 |
| 6gg/settimana | 276 | costo_azienda / 276 |

### 6. Validazione con dati contabili reali (MSITS)

Confronta sistematicamente le assunzioni del modello con i dati contabili:

1. Estrai ricavi, food cost, affitto, utenze dalla situazione contabile
2. Calcola food cost % reale = MERCI_ACQUISTI / (VENDITE + CORRISPETTIVI)
3. Calcola BEP_reale = costi_fissi_reali / margine_lorde_reale
4. Confronta con le assunzioni del modello
5. **Il gap è quasi sempre nel margine lordo**, non nei costi fissi

See `references/analisi-contabile-confronto.md` for the full methodology with account code mapping.

## Vedi anche

- `references/calcolo-italian-labor-costs.py` — Calcolatore Python per reverse-engineering RAL da netto
- `references/scenario-ibrido-socio-srl.md` — Alternativa "socio SRL + amministratore + dividendi"
- `references/analisi-contabile-confronto.md` — Metodologia validazione con MSITS