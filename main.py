#!/usr/bin/env python3
"""
Anthropic Impact Assessment Framework
Author: Pranay M.

Comprehensive system for evaluating humanity's long-term influence
on Earth's biosphere and beyond.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║           🌍 ANTHROPIC IMPACT ASSESSMENT FRAMEWORK 🌍                          ║
║                    Long-Term Human Influence Evaluation                        ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Biosphere Impact Analyzer", "biosphere", "Analyze biosphere impacts"),
    "2": ("Geological Footprint Assessor", "geological", "Assess geological footprint"),
    "3": ("Atmospheric Change Modeler", "atmospheric", "Model atmospheric changes"),
    "4": ("Biodiversity Impact Tracker", "biodiversity", "Track biodiversity impacts"),
    "5": ("Resource Extraction Evaluator", "resource", "Evaluate resource extraction"),
    "6": ("Long-term Trajectory Modeler", "trajectory", "Model long-term trajectories"),
    "7": ("Extraterrestrial Impact Assessor", "extraterrestrial", "Assess space impacts"),
    "8": ("Reversibility Analyzer", "reversibility", "Analyze impact reversibility"),
    "9": ("Legacy Predictor", "legacy", "Predict long-term legacy"),
    "10": ("Impact Dashboard", "dashboard", "View anthropic impact dashboard")
}

SYSTEM_PROMPTS = {
    "biosphere": """You are an expert in ecology and planetary science.

For each biosphere impact analysis, evaluate:

1. **Ecosystem Modification**: How humans alter ecosystems
2. **Species Relationships**: Impact on food webs, interactions
3. **Biogeochemical Cycles**: Carbon, nitrogen, water cycle effects
4. **Evolutionary Pressure**: How we shape evolution
5. **Planetary Boundaries**: Crossing safe limits
6. **Systemic Effects**: Cascading biosphere changes

Analyze human impacts on Earth's biosphere.""",

    "geological": """You are an expert in geology and the Anthropocene.

For each geological footprint assessment, examine:

1. **Stratigraphic Markers**: What we leave in rock record
2. **Landscape Modification**: Terraforming Earth's surface
3. **Sediment Alterations**: Changes to sediment flows
4. **Mineral Extraction**: Mining and quarrying impacts
5. **Underground Modifications**: Subsurface changes
6. **Geological Longevity**: How long evidence persists

Assess humanity's geological footprint.""",

    "atmospheric": """You are an expert in atmospheric science and climate.

For each atmospheric change model, analyze:

1. **Composition Changes**: GHG, pollutants, aerosols
2. **Climate Forcing**: Radiative forcing analysis
3. **Weather Pattern Shifts**: Changing weather
4. **Long-term Projections**: Future atmospheric state
5. **Tipping Points**: Potential irreversible changes
6. **Recovery Timescales**: How long to return to baseline

Model anthropogenic atmospheric changes.""",

    "biodiversity": """You are an expert in conservation biology and extinction.

For each biodiversity impact assessment, track:

1. **Extinction Rates**: Species loss rates
2. **Population Declines**: Abundance reductions
3. **Habitat Loss**: Ecosystem destruction
4. **Invasion Effects**: Introduced species impacts
5. **Genetic Impacts**: Diversity loss
6. **Recovery Potential**: Can biodiversity recover?

Track human impacts on global biodiversity.""",

    "resource": """You are an expert in resource economics and sustainability.

For each resource extraction evaluation, assess:

1. **Resource Depletion**: Non-renewable extraction
2. **Renewable Overuse**: Exceeding sustainable yield
3. **Waste Generation**: Material throughput
4. **Energy Systems**: Energy extraction impacts
5. **Future Availability**: Resource trajectories
6. **Substitution Potential**: Alternatives available

Evaluate resource extraction impacts.""",

    "trajectory": """You are an expert in futures studies and long-term modeling.

For each trajectory model, project:

1. **Current Trends**: Where we're headed
2. **Scenario Development**: Alternative futures
3. **Feedback Dynamics**: Self-reinforcing/limiting effects
4. **Critical Thresholds**: Points of no return
5. **Intervention Effects**: How actions change trajectory
6. **Multi-Century Projections**: Very long-term outcomes

Model long-term impact trajectories.""",

    "extraterrestrial": """You are an expert in space science and astrobiology.

For each extraterrestrial impact assessment, evaluate:

1. **Space Debris**: Orbital pollution
2. **Planetary Protection**: Contamination of other worlds
3. **Radio Signature**: Our electromagnetic presence
4. **Space Resource Use**: Asteroid/lunar extraction
5. **Terraforming Potential**: Modifying other worlds
6. **Cosmic Longevity**: How far our influence reaches

Assess human impacts beyond Earth.""",

    "reversibility": """You are an expert in restoration ecology and remediation.

For each reversibility analysis, evaluate:

1. **Reversible Impacts**: What can be undone
2. **Irreversible Changes**: Permanent alterations
3. **Recovery Timescales**: How long recovery takes
4. **Active Restoration**: What requires intervention
5. **Passive Recovery**: What heals naturally
6. **Hysteresis Effects**: Changed return states

Analyze reversibility of human impacts.""",

    "legacy": """You are an expert in deep time and long-term consequences.

For each legacy prediction, forecast:

1. **Immediate Legacy**: Next centuries
2. **Geological Legacy**: What remains in rocks
3. **Biological Legacy**: Evolutionary consequences
4. **Technological Legacy**: Artifacts that persist
5. **Information Legacy**: What knowledge survives
6. **Cosmic Legacy**: Our mark on the universe

Predict humanity's long-term legacy.""",

    "dashboard": """You are an expert in planetary assessment and monitoring.

For each dashboard, generate:

1. **Impact Overview**: Current human footprint
2. **Trend Analysis**: How impacts are changing
3. **Critical Indicators**: Most concerning metrics
4. **Recovery Status**: Where healing occurs
5. **Trajectory Forecast**: Where we're heading
6. **Priority Actions**: Most important interventions

View anthropic impact assessment dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🌍 Impact Assessment Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=40)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🌍 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🌍 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Anthropic Impact Assessment Framework![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
