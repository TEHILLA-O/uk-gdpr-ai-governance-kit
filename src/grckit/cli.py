"""Typer CLI for the UK GDPR and AI governance starter kit."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from grckit.catalog import FRAMEWORKS, TEMPLATES
from grckit.coverage import compute_coverage
from grckit.paths import templates_root
from grckit.scaffold import scaffold_pack
from grckit.validate import summarise, validate_path

app = typer.Typer(
    name="grckit",
    help="UK GDPR, ISO 27001 and AI governance starter kit.",
    no_args_is_help=True,
    add_completion=False,
)
console = Console()
error_console = Console(stderr=True)


@app.command("list")
def list_templates() -> None:
    """List all templates and frameworks in the kit."""
    framework_table = Table(title="Frameworks", show_lines=False)
    framework_table.add_column("#", justify="right", style="cyan")
    framework_table.add_column("Framework")
    for index, name in enumerate(FRAMEWORKS, start=1):
        framework_table.add_row(str(index), name)
    console.print(framework_table)

    root = templates_root()
    console.print("[bold]Templates[/bold]")
    missing = 0
    for entry in TEMPLATES:
        exists = (root / entry.relative_path).is_file()
        path_label = entry.relative_path if exists else f"{entry.relative_path} (missing)"
        if not exists:
            missing += 1
        console.print(
            f"  [green]{path_label}[/green]  {entry.framework}  {entry.title}  ({entry.kind})"
        )
    if missing:
        error_console.print(f"[red]{missing} template file(s) are missing.[/red]")
        raise typer.Exit(code=1)


@app.command("init")
def init_pack(
    org: Annotated[str, typer.Option("--org", help="Organisation name to insert into templates.")],
    out: Annotated[
        Path,
        typer.Option("--out", help="Directory to write the customised compliance pack."),
    ] = Path("./compliance-pack"),
    force: Annotated[
        bool,
        typer.Option("--force", help="Overwrite a non-empty output directory."),
    ] = False,
) -> None:
    """Scaffold a customised starter compliance pack."""
    try:
        written = scaffold_pack(org, out, force=force)
    except (ValueError, FileExistsError, FileNotFoundError) as exc:
        error_console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc

    table = Table(title=f"Compliance pack for {org}")
    table.add_column("Written file", style="green")
    for path in written:
        table.add_row(str(path))
    console.print(table)
    console.print(f"[bold]Scaffolded {len(written)} files into {out}[/bold]")


@app.command("validate")
def validate_registers(
    path: Annotated[Path, typer.Argument(help="CSV file or directory of registers to validate.")],
) -> None:
    """Validate CSV registers and exit non-zero when errors are found."""
    try:
        results = validate_path(path)
    except (FileNotFoundError, ValueError) as exc:
        error_console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=2) from exc

    summary = Table(title="Register validation summary")
    summary.add_column("File", overflow="fold", min_width=28)
    summary.add_column("Schema", overflow="fold", min_width=22)
    summary.add_column("Rows", justify="right")
    summary.add_column("Errors", justify="right")
    summary.add_column("Warnings", justify="right")
    summary.add_column("Status")

    for result in results:
        status = "[green]PASS[/green]" if result.ok else "[red]FAIL[/red]"
        summary.add_row(
            result.path.name,
            result.schema_name,
            str(result.row_count),
            str(result.error_count),
            str(result.warning_count),
            status,
        )
    console.print(summary)
    for result in results:
        console.print(
            f"{result.path.name}: {result.schema_name} — "
            f"{result.row_count} rows, {result.error_count} errors, "
            f"{'PASS' if result.ok else 'FAIL'}"
        )

    findings = [finding for result in results for finding in result.findings]
    if findings:
        detail = Table(title="Findings")
        detail.add_column("File")
        detail.add_column("Row", justify="right")
        detail.add_column("Field")
        detail.add_column("Severity")
        detail.add_column("Message")
        for finding in findings:
            severity = (
                "[red]error[/red]" if finding.severity == "error" else "[yellow]warning[/yellow]"
            )
            detail.add_row(
                finding.file,
                "" if finding.row is None else str(finding.row),
                finding.field,
                severity,
                finding.message,
            )
        console.print(detail)

    errors, warnings = summarise(results)
    if errors:
        error_console.print(f"[red]Validation failed with {errors} error(s).[/red]")
        raise typer.Exit(code=1)

    console.print(f"[green]Validation passed[/green] ({warnings} warning(s)).")


@app.command("coverage")
def coverage_report(
    mapping: Annotated[
        Path | None,
        typer.Option(
            "--map", help="Optional path to a control mapping CSV. Defaults to the kit mapping."
        ),
    ] = None,
) -> None:
    """Print framework control coverage statistics from the mapping CSV."""
    try:
        report = compute_coverage(mapping)
    except FileNotFoundError as exc:
        error_console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=2) from exc

    table = Table(title="Framework control coverage")
    table.add_column("Framework")
    table.add_column("Covered", justify="right")
    table.add_column("Baseline", justify="right")
    table.add_column("Coverage", justify="right")
    table.add_row(
        "ISO/IEC 27001:2022 Annex A",
        str(report.iso_controls),
        str(report.iso_expected),
        f"{report.iso_coverage_pct}%",
    )
    table.add_row(
        "UK GDPR articles (distinct)",
        str(len(report.uk_gdpr_articles)),
        "—",
        ", ".join(report.uk_gdpr_articles) or "—",
    )
    table.add_row(
        "UK Cyber Essentials themes",
        str(len(report.cyber_essentials_themes)),
        "5",
        f"{report.cyber_coverage_pct}%",
    )
    table.add_row(
        "NIST AI RMF functions",
        str(len(report.nist_ai_rmf_functions)),
        "4",
        f"{report.nist_coverage_pct}%",
    )
    console.print(table)

    theme_table = Table(title="ISO 27001 Annex A themes in the map")
    theme_table.add_column("Theme")
    theme_table.add_column("Controls", justify="right")
    for theme, count in report.iso_themes.items():
        theme_table.add_row(theme, str(count))
    console.print(theme_table)

    console.print(
        f"Mapped rows: {report.rows}. "
        f"Cyber Essentials themes: {', '.join(report.cyber_essentials_themes) or 'none'}. "
        f"NIST AI RMF: {', '.join(report.nist_ai_rmf_functions) or 'none'}. "
        f"ISO controls with no Cyber Essentials mapping: {report.unmapped_cyber}."
    )
    console.print(f"Source: {report.source}")
