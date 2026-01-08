"""
Visual Difference Engine - Command Line Interface
"""

import click
import os
from pathlib import Path
from src.vde import compare_pdfs


@click.command()
@click.option('--baseline', '-a', required=True, type=click.Path(exists=True),
              help='Path to baseline PDF (PDF A)')
@click.option('--revised', '-b', required=True, type=click.Path(exists=True),
              help='Path to revised PDF (PDF B)')
@click.option('--output', '-o', required=True, type=click.Path(),
              help='Path for output PDF with differences')
@click.option('--config', '-c', type=click.Path(exists=True),
              help='Path to configuration file (YAML)')
@click.option('--dpi', type=int, default=300,
              help='Rasterization DPI (default: 300)')
@click.option('--alpha', type=float, default=0.35,
              help='Highlight transparency 0-1 (default: 0.35)')
@click.option('--method', type=click.Choice(['pixel', 'feature']), default='pixel',
              help='Comparison method for diagrams (default: pixel)')
@click.option('--grayscale', is_flag=True,
              help='Convert base to grayscale for better contrast')
@click.option('--no-summary', is_flag=True,
              help='Skip summary page generation')
@click.option('--no-optimize', is_flag=True,
              help='Skip PDF optimization')
def main(baseline, revised, output, config, dpi, alpha, method, grayscale, 
         no_summary, no_optimize):
    """
    Visual Difference Engine (VDE)
    
    Compare two PDF files and generate a marked-up PDF highlighting
    additions (green) and deletions (red).
    
    Example:
        python main.py --baseline old.pdf --revised new.pdf --output diff.pdf
    """
    
    click.echo("=" * 60)
    click.echo("Visual Difference Engine (VDE)")
    click.echo("=" * 60)
    
    # Load or create config
    if config:
        import yaml
        with open(config, 'r') as f:
            cfg = yaml.safe_load(f)
        # Save temporary config
        import tempfile
        temp_config = tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', 
                                                   delete=False)
        yaml.dump(cfg, temp_config)
        temp_config.close()
        config = temp_config.name
    else:
        # Use default config file if it exists
        default_config_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
        if os.path.exists(default_config_path):
            config = default_config_path
        else:
            # Create minimal override config with command-line options
            # The VDE will merge this with its defaults
            cfg_override = {}
            
            if dpi != 300:
                cfg_override['rendering'] = {'dpi': dpi}
            
            if alpha != 0.35:
                if 'colors' not in cfg_override:
                    cfg_override['colors'] = {}
                cfg_override['colors']['alpha'] = alpha
            
            if method != 'pixel':
                if 'comparison' not in cfg_override:
                    cfg_override['comparison'] = {}
                cfg_override['comparison']['method'] = method
            
            if grayscale or no_summary or no_optimize:
                cfg_override['output'] = {
                    'grayscale_base': grayscale,
                    'include_summary': not no_summary,
                    'optimize_pdf': not no_optimize
                }
            
            # Only create temp config if there are overrides
            if cfg_override:
                import tempfile
                import yaml
                temp_config = tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', 
                                                           delete=False)
                yaml.dump(cfg_override, temp_config)
                temp_config.close()
                config = temp_config.name
            else:
                config = None
    
    try:
        # Run comparison
        stats = compare_pdfs(baseline, revised, output, config)
        
        click.echo("\n" + "=" * 60)
        click.echo("Comparison Summary")
        click.echo("=" * 60)
        click.echo(f"Total pages: {stats['total_pages']}")
        click.echo(f"Pages with changes: {stats['pages_with_changes']}")
        click.echo(f"Text additions: {stats['text_additions']}")
        click.echo(f"Text deletions: {stats['text_deletions']}")
        click.echo(f"Visual changes: {stats['visual_changes']}")
        click.echo("=" * 60)
        click.echo(f"\nOutput saved to: {output}")
        click.echo(click.style("✓ Success!", fg='green', bold=True))
        
    except Exception as e:
        click.echo(click.style(f"\n✗ Error: {str(e)}", fg='red', bold=True))
        raise click.Abort()
    
    finally:
        # Clean up temporary config if created
        if not config and 'temp_config' in locals():
            os.unlink(temp_config.name)


if __name__ == '__main__':
    main()
