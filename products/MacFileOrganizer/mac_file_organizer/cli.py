#!/usr/bin/env python3
"""
MacFileOrganizer 命令行界面
"""

import os
import sys
import typer
from pathlib import Path
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich import print as rprint

from .organizer import FileOrganizer, OrganizerConfig
from .utils.config_utils import load_config, save_config

app = typer.Typer(
    name="macfileorganizer",
    help="macOS智能文件整理工具",
    add_completion=False,
    no_args_is_help=True,
)

console = Console()

def print_banner():
    banner = (
        "MacFileOrganizer v1.0.0 - macOS智能文件整理工具\n"
        "================================================\n"
        "让AI帮你管理文件，释放创造力"
    )
    console.print(Panel.fit(banner, border_style="cyan"))

@app.command()
def organize(
    path: str = typer.Argument(".", help="要整理的目录路径"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="输出目录路径"),
    config: Optional[str] = typer.Option(None, "--config", "-c", help="配置文件路径"),
    preview: bool = typer.Option(True, "--preview/--no-preview", help="是否预览整理效果"),
    execute: bool = typer.Option(False, "--execute/--dry-run", help="执行整理或仅模拟运行"),
    ai: bool = typer.Option(False, "--ai/--no-ai", help="启用AI智能分类"),
    backup: bool = typer.Option(True, "--backup/--no-backup", help="是否创建备份"),
    incremental: bool = typer.Option(False, "--incremental/--full", help="增量模式"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="详细输出模式"),
):
    """整理指定目录的文件"""
    print_banner()
    
    if config:
        config_path = Path(config).expanduser()
        if not config_path.exists():
            console.print(f"[red]配置文件不存在: {config_path}[/red]")
            sys.exit(1)

    organizer_config = OrganizerConfig(
        source_path=path, output_path=output, rules_path=config,
        ai_enabled=ai, preview_mode=preview, backup_enabled=backup,
        incremental_mode=incremental, dry_run=not execute,
    )
    
    organizer = FileOrganizer(organizer_config)
    
    if preview:
        console.print("[cyan]正在扫描文件...[/cyan]")
        with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
            task = progress.add_task("扫描中...", total=None)
            preview_results = organizer.preview()
            progress.update(task, completed=1)
        
        _display_preview_results(preview_results)
        
        if not execute:
            console.print("\n[yellow]提示: 使用 --execute 参数执行整理操作[/yellow]")
            return
    
    if execute:
        console.print("[cyan]正在执行文件整理...[/cyan]")
        with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
            task = progress.add_task("整理中...", total=None)
            results = organizer.execute(preview_results if preview else None)
            progress.update(task, completed=1)
        _display_execution_results(results)

@app.command()
def stats(
    path: Optional[str] = typer.Option(None, "--path", "-p", help="分析目录路径"),
    fmt: str = typer.Option("table", "--format", "-f", help="输出格式 (table, json, csv)"),
):
    """显示文件统计信息"""
    from .scanner import FileScanner
    
    scan_path = path or "."
    scanner = FileScanner()
    
    console.print(f"[cyan]正在分析目录: {scan_path}[/cyan]")
    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), console=console) as progress:
        task = progress.add_task("分析中...", total=None)
        files = scanner.scan(scan_path)
        progress.update(task, completed=1)
    
    total_size = sum(f["size"] for f in files)
    file_types = {}
    
    for file in files:
        ext = file["extension"]
        file_types[ext] = file_types.get(ext, 0) + 1
    
    if fmt == "table":
        table = Table(title=f"文件统计 - {scan_path}")
        table.add_column("文件类型", style="cyan")
        table.add_column("数量", justify="right", style="green")
        table.add_column("占比", justify="right", style="yellow")
        
        for ext, count in sorted(file_types.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / len(files)) * 100
            table.add_row(ext or "无扩展名", str(count), f"{percentage:.1f}%")
        
        console.print(table)
        console.print(Panel.fit(
            f"总文件数: {len(files)}\n"
            f"总大小: {total_size / (1024*1024):.2f} MB\n"
            f"平均文件大小: {total_size / len(files) / 1024:.2f} KB",
            title="汇总信息", border_style="blue",
        ))
    elif fmt == "json":
        import json
        console.print(json.dumps({
            "path": scan_path, "total_files": len(files),
            "total_size_mb": total_size / (1024*1024), "file_types": file_types,
        }, indent=2, ensure_ascii=False))
    elif fmt == "csv":
        console.print("文件类型,数量,占比%")
        for ext, count in sorted(file_types.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / len(files)) * 100
            console.print(f"{ext or '无扩展名'},{count},{percentage:.1f}")

def _display_preview_results(results: list):
    """显示预览结果"""
    if not results:
        console.print("[yellow]未找到需要整理的文件[/yellow]")
        return
    
    total = len(results)
    to_move = sum(1 for r in results if not r.get("skipped") and not r.get("error"))
    skipped = sum(1 for r in results if r.get("skipped"))
    errors = sum(1 for r in results if r.get("error"))
    
    table = Table(title="整理预览")
    table.add_column("源文件", style="cyan", no_wrap=True)
    table.add_column("目标位置", style="green")
    table.add_column("类型", style="yellow")
    table.add_column("状态", style="magenta")
    
    for item in results[:20]:
        source = item.get("source", "未知")
        target = item.get("target", "未分类")
        file_type = item.get("file_type", "未知")
        
        if item.get("error"):
            status = f"[red]错误: {item['error']}[/red]"
        elif item.get("skipped"):
            status = "[yellow]跳过[/yellow]"
        else:
            status = "[green]待整理[/green]"
        
        if len(source) > 50:
            source = "..." + source[-47:]
        if len(target) > 40:
            target = "..." + target[-37:]
        
        table.add_row(source, target, file_type, status)
    
    console.print(table)
    console.print(Panel.fit(
        f"总计: {total} 文件 | 待整理: {to_move} | 跳过: {skipped} | 错误: {errors}",
        title="统计", border_style="blue",
    ))

def _display_execution_results(results: dict):
    """显示执行结果"""
    data = results["results"]
    stats = results["stats"]
    
    success_count = len(data["success"])
    skipped_count = len(data["skipped"])
    failed_count = len(data["failed"])
    
    console.print("\n[bold green]整理完成![/bold green]")
    console.print(Panel.fit(
        f"成功: {success_count}\n跳过: {skipped_count}\n失败: {failed_count}\n"
        f"总文件数: {stats['total_files']}\n执行时间: "
        f"{((stats['end_time'] - stats['start_time']).total_seconds() if stats.get('start_time') and stats.get('end_time') else 'N/A')}",
        title="执行结果", border_style="green",
    ))
    
    if success_count > 0 or failed_count > 0:
        table = Table(title="详细结果")
        table.add_column("状态", style="cyan")
        table.add_column("源文件", style="yellow")
        table.add_column("目标位置", style="green")
        
        for item in data["success"][:10]:
            table.add_row("[green]OK[/green]", item.get("source", "-"), item.get("target", "-"))
        
        for item in data["failed"][:5]:
            err = item.get("error", "未知错误")
            table.add_row("[red]FAIL[/red]", item.get("source", "-"), f"[red]{err}[/red]")
        
        if success_count > 10 or failed_count > 5:
            console.print(f"... 还有 {success_count - 10} 个成功, {failed_count - 5} 个失败未显示")
        
        console.print(table)

def main():
    app()

if __name__ == "__main__":
    main()
