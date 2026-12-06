"""Descarga de contratos de obra de SECOP II desde datos.gov.co."""

from pathlib import Path
from urllib.parse import urlencode

import pandas as pd

URL = "https://www.datos.gov.co/resource/jbjy-vk9h.csv"
SALIDA = Path("data/raw/secop_obras.csv")


def descargar_contratos(where: str, tamano_pagina: int = 10000) -> pd.DataFrame:
    paginas = []
    offset = 0
    while True:
        params = urlencode(
            {"$where": where, "$order": ":id", "$limit": tamano_pagina, "$offset": offset}
        )
        pagina = pd.read_csv(f"{URL}?{params}", dtype=str)
        paginas.append(pagina)
        if len(pagina) < tamano_pagina:
            break
        offset += tamano_pagina
    return pd.concat(paginas, ignore_index=True)


def main() -> None:
    df = descargar_contratos("tipo_de_contrato = 'Obra'")
    df.to_csv(SALIDA, index=False)
    print(df.shape)


if __name__ == "__main__":
    main()