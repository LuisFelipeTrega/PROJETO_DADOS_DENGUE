


def corrigir_texto(texto):
    if not isinstance(texto, str):
        return texto

    if "Ã" in texto or "Â" in texto:
        try:
            return texto.encode("latin1").decode("utf-8")
        except UnicodeError:
            return texto

    return texto


def correcao_escrita_dos_dados(ibge):
    ibge = ibge.copy()

    ibge["nome"] = ibge["nome"].apply(corrigir_texto)

    return ibge


def normalize(ibge):
    ibge = correcao_escrita_dos_dados(ibge)

    return ibge

def idade_real(df):
    df['IDADE_REAL'] = df['NU_IDADE_N'] % 1000

    df.loc[df['NU_IDADE_N'] // 1000 < 4, 'IDADE_REAL'] = 0

    mask = df['IDADE_REAL'] > 120

    df.loc[mask, 'IDADE_REAL'] = df.loc[mask, "IDADE_REAL"] % 100

    return df




    


