"""
split_pdf.py — Divide un PDF en partes de máximo 24 MB.

Uso:
    python split_pdf.py archivo.pdf
    python split_pdf.py archivo.pdf --max-mb 20       # tamaño personalizado
    python split_pdf.py archivo.pdf --output carpeta  # carpeta de salida

Requisitos:
    pip install pypdf
"""

import argparse
import io
import sys
from pathlib import Path

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    sys.exit(
        "Falta la librería 'pypdf'. Instalala con:\n"
        "    pip install pypdf"
    )


def split_pdf(reader: PdfReader, max_bytes: int, output_dir: Path, stem: str) -> list[Path]:
    """
    Divide el PDF en partes que no superen max_bytes.

    Agrega páginas una por una al chunk actual y mide el tamaño resultante.
    Cuando agregar la siguiente página haría superar el límite, cierra ese
    chunk y comienza uno nuevo.
    """
    total = len(reader.pages)
    parts: list[Path] = []
    part_num = 1
    start = 0

    while start < total:
        end = start  # 'end' es exclusivo; empieza apuntando a 0 páginas

        while end < total:
            # Prueba incluir la página 'end'
            writer = PdfWriter()
            for i in range(start, end + 1):
                writer.add_page(reader.pages[i])

            buf = io.BytesIO()
            writer.write(buf)
            size = buf.tell()

            if size > max_bytes:
                if end == start:
                    # Una sola página ya supera el límite; no podemos dividir más
                    end += 1
                    print(
                        f"  ⚠️  Advertencia: la página {start + 1} sola pesa "
                        f"{size / 1_048_576:.1f} MB (supera el límite). "
                        f"Se incluye igualmente en la parte {part_num}."
                    )
                # 'end' queda como el límite exclusivo del chunk actual
                break
            else:
                end += 1  # esta página entra; intenta agregar la siguiente

        # Escribe el chunk [start, end)
        writer = PdfWriter()
        for i in range(start, end):
            writer.add_page(reader.pages[i])

        out_path = output_dir / f"{stem}_parte{part_num:02d}.pdf"
        with open(out_path, "wb") as f:
            writer.write(f)

        size_mb = out_path.stat().st_size / 1_048_576
        print(
            f"  Parte {part_num:02d}: páginas {start + 1}–{end}"
            f"  →  {out_path.name}  ({size_mb:.1f} MB)"
        )
        parts.append(out_path)
        part_num += 1
        start = end

    return parts


def main():
    parser = argparse.ArgumentParser(
        description="Divide un PDF en partes de máximo N MB."
    )
    parser.add_argument("pdf", help="Ruta al archivo PDF")
    parser.add_argument(
        "--max-mb",
        type=float,
        default=24.0,
        help="Tamaño máximo de cada parte en MB (default: 24)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Carpeta de salida (default: <nombre_pdf>_partes/ junto al archivo)",
    )
    args = parser.parse_args()

    input_path = Path(args.pdf).resolve()
    if not input_path.exists():
        sys.exit(f"Archivo no encontrado: {input_path}")
    if input_path.suffix.lower() != ".pdf":
        sys.exit("El archivo debe tener extensión .pdf")

    max_bytes = int(args.max_mb * 1_048_576)

    output_dir = Path(args.output).resolve() if args.output else (
        input_path.parent / f"{input_path.stem}_partes"
    )

    input_size_mb = input_path.stat().st_size / 1_048_576
    print(f"\nArchivo : {input_path.name}  ({input_size_mb:.1f} MB)")
    print(f"Límite  : {args.max_mb} MB por parte")
    print(f"Salida  : {output_dir}\n")

    if input_path.stat().st_size <= max_bytes:
        print("El archivo ya es más pequeño que el límite. No hace falta dividirlo.")
        sys.exit(0)

    output_dir.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(input_path))

    if len(reader.pages) == 0:
        sys.exit("El PDF no tiene páginas.")

    parts = split_pdf(reader, max_bytes, output_dir, input_path.stem)
    print(f"\nListo. {len(parts)} parte(s) guardada(s) en: {output_dir}")


if __name__ == "__main__":
    main()
