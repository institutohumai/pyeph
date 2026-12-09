"""Tests para el módulo pyeph.calc.poverty (Poverty)."""
import pandas as pd
import pytest

from pyeph.calc.poverty import Poverty


def canasta_sintetica():
    return pd.DataFrame({
        'periodo': ['2024.1', '2024.1'],
        'region': ['GBA', 'Pampeana'],
        'codigo': [1, 43],
        'CBA': [100.0, 100.0],
        'CBT': [200.0, 200.0],
    })


def _eph(filas):
    # Varón de 30 años (CH04=1, CH06=30) -> adulto equivalente = 1.0 exacto
    defaults = {'ANO4': 2024, 'TRIMESTRE': 1, 'CH04': 1, 'CH06': 30, 'REGION': 1, 'PONDIH': 10}
    return pd.DataFrame([{**defaults, **fila} for fila in filas])


def test_household_conserva_hogares_con_mismo_codusu_y_distinto_nro_hogar():
    """Regresión PR #15: mismo CODUSU, distinto NRO_HOGAR, igual PONDIH y situación."""
    df = _eph([
        {'CODUSU': 'V1', 'NRO_HOGAR': 1, 'ITF': 50},   # indigente (10)
        {'CODUSU': 'V1', 'NRO_HOGAR': 2, 'ITF': 50},   # indigente (10)
        {'CODUSU': 'V2', 'NRO_HOGAR': 1, 'ITF': 150},  # pobre (10)
        {'CODUSU': 'V3', 'NRO_HOGAR': 1, 'ITF': 300},  # no pobre (10)
    ])
    res = Poverty(df, basket=canasta_sintetica()).household()

    assert res.loc['Valor', 'Indigencia (#)'] == 20
    assert res.loc['Valor', 'Indigencia (%)'] == pytest.approx(0.5)
    assert res.loc['Valor', 'Pobreza (#)'] == 30
    assert res.loc['Valor', 'Pobreza (%)'] == pytest.approx(0.75)


def test_household_deduplica_integrantes_y_separa_umbrales_por_hogar():
    """La PK (CODUSU, NRO_HOGAR) deduplica integrantes y separa umbrales por hogar."""
    df = _eph([
        # V1 hogar 1: 2 integrantes (CBA=200, CBT=400) -> ITF=150 es indigente
        {'CODUSU': 'V1', 'NRO_HOGAR': 1, 'ITF': 150, 'PONDIH': 10},
        {'CODUSU': 'V1', 'NRO_HOGAR': 1, 'ITF': 150, 'PONDIH': 10},
        # V1 hogar 2: 1 integrante (CBA=100, CBT=200) -> ITF=150 es pobre
        {'CODUSU': 'V1', 'NRO_HOGAR': 2, 'ITF': 150, 'PONDIH': 10},
        # V2 hogar 1: 1 integrante (CBA=100, CBT=200) -> ITF=300 es no pobre
        {'CODUSU': 'V2', 'NRO_HOGAR': 1, 'ITF': 300, 'PONDIH': 20},
    ])
    res = Poverty(df, basket=canasta_sintetica()).household()

    assert res.loc['Valor', 'Indigencia (#)'] == 10
    assert res.loc['Valor', 'Indigencia (%)'] == pytest.approx(0.25)
    assert res.loc['Valor', 'Pobreza (#)'] == 20
    assert res.loc['Valor', 'Pobreza (%)'] == pytest.approx(0.5)


def test_population_calcula_tasas_y_cantidades():
    """En población cuenta cada integrante ponderado y Pobreza acumula Indigencia."""
    df = _eph([
        {'CODUSU': 'V1', 'NRO_HOGAR': 1, 'ITF': 100, 'PONDIH': 10},  # indigente (20 pers)
        {'CODUSU': 'V1', 'NRO_HOGAR': 1, 'ITF': 100, 'PONDIH': 10},
        {'CODUSU': 'V2', 'NRO_HOGAR': 1, 'ITF': 300, 'PONDIH': 10},  # pobre (20 pers)
        {'CODUSU': 'V2', 'NRO_HOGAR': 1, 'ITF': 300, 'PONDIH': 10},
        {'CODUSU': 'V3', 'NRO_HOGAR': 1, 'ITF': 300, 'PONDIH': 40},  # no pobre (40 pers)
    ])
    res = Poverty(df, basket=canasta_sintetica()).population()

    assert res.loc['Valor', 'Indigencia (#)'] == 20
    assert res.loc['Valor', 'Indigencia (%)'] == pytest.approx(0.25)
    assert res.loc['Valor', 'Pobreza (#)'] == 40
    assert res.loc['Valor', 'Pobreza (%)'] == pytest.approx(0.5)


def test_population_group_by():
    """population(group_by=...) desagrega por una o múltiples columnas."""
    df = _eph([
        {'CODUSU': 'A1', 'NRO_HOGAR': 1, 'REGION': 1, 'CH04': 1, 'ITF': 50, 'PONDIH': 10},
        {'CODUSU': 'A2', 'NRO_HOGAR': 1, 'REGION': 1, 'CH04': 1, 'ITF': 120, 'PONDIH': 10},
        {'CODUSU': 'A3', 'NRO_HOGAR': 1, 'REGION': 1, 'CH04': 1, 'ITF': 300, 'PONDIH': 20},
        {'CODUSU': 'B1', 'NRO_HOGAR': 1, 'REGION': 43, 'CH04': 2, 'ITF': 50, 'PONDIH': 10},
        {'CODUSU': 'B2', 'NRO_HOGAR': 1, 'REGION': 43, 'CH04': 2, 'ITF': 120, 'PONDIH': 30},
        {'CODUSU': 'B3', 'NRO_HOGAR': 1, 'REGION': 43, 'CH04': 2, 'ITF': 300, 'PONDIH': 10},
    ])
    calc = Poverty(df, basket=canasta_sintetica())

    por_region = calc.population(group_by='REGION')
    assert por_region.loc[1, 'Indigencia (%)'] == pytest.approx(0.25)
    assert por_region.loc[1, 'Pobreza (%)'] == pytest.approx(0.5)
    assert por_region.loc[43, 'Indigencia (%)'] == pytest.approx(0.2)
    assert por_region.loc[43, 'Pobreza (%)'] == pytest.approx(0.8)

    por_region_y_sexo = calc.population(group_by=['REGION', 'CH04'])
    assert por_region_y_sexo.loc[(1, 1), 'Indigencia (#)'] == 10
    assert por_region_y_sexo.loc[(1, 1), 'Pobreza (#)'] == 20
    assert por_region_y_sexo.loc[(43, 2), 'Indigencia (#)'] == 10
    assert por_region_y_sexo.loc[(43, 2), 'Pobreza (#)'] == 40
