import click
from rich import print
from pathlib import Path

from PIL import Image


@click.command()
@click.option("--input", "-i", "input_path", required=True, help="Caminho da imagem de entrada")
@click.option(
    "--output-format",
    "-f",
    "output_format",
    required=True,
    help="Formato de saída desejado (ex: jpg, png)",
)
def main(input_path: str, output_format: str) -> None:
    """Converte uma imagem para outro formato.

    Exemplo de uso:

        python app.py --input imagem.png --output-format jpg
    """

    print("[green]Conversor de imagens iniciado[/green]")

    input_file = Path(input_path)

    if not input_file.exists():
        print(f"[red]Arquivo de entrada não encontrado:[/red] [bold]{input_file}[/bold]")
        raise SystemExit(1)

    # Normaliza o formato de saída (ex.: JPG, PNG)
    output_format_normalized = output_format.lower().strip()

    # Define nome padrão para o arquivo de saída, no mesmo diretório
    output_file = input_file.with_stem(input_file.stem + "_converted").with_suffix(
        f".{output_format_normalized}"
    )

    print(f"Arquivo de entrada: [cyan]{input_file}[/cyan]")
    print(f"Formato de saída: [cyan]{output_format_normalized}[/cyan]")
    print(f"Arquivo de saída: [cyan]{output_file}[/cyan]")

    try:
        with Image.open(input_file) as img:
            # Para alguns formatos (como JPEG), garante modo compatível
            if output_format_normalized.lower() in {"jpg", "jpeg"} and img.mode in {"RGBA", "P"}:
                img = img.convert("RGB")

            img.save(output_file, format=output_format_normalized.upper())
    except Exception as exc:  # noqa: BLE001
        print("[red]Erro ao converter a imagem:[/red]", exc)
        raise SystemExit(1) from exc

    print("[bold green]Conversão concluída com sucesso![/bold green]")


if __name__ == "__main__":
    main()
