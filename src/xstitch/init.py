import json
from pathlib import Path
from datetime import datetime, timezone

from .config import (
    DEFAULT_GRID_WIDTH,
    DEFAULT_GRID_HEIGHT,
    DEFAULT_PROJECT_ID,
    DEFAULT_PROJECT_NAME,
    SCHEMA_VERSION,
    COORDINATE_ORIGIN,
    COORDINATE_X_DIRECTION,
    COORDINATE_Y_DIRECTION,
)


def init_project(data_dir: Path, name: str = None, force: bool = False) -> dict:
    """
    Initialize a cross-stitch project data directory.
    
    Args:
        data_dir: Path to the data directory (typically data/)
        name: Optional project name (defaults to DEFAULT_PROJECT_NAME)
        force: If True, overwrite existing project.json
    
    Returns:
        dict with keys: 'data_dir', 'project_created', 'project_existed'
    
    Raises:
        ValueError: If existing project.json contains invalid JSON and force=False
    """
    if name is None:
        name = DEFAULT_PROJECT_NAME
    
    # Validate grid dimensions are positive integers
    if not isinstance(DEFAULT_GRID_WIDTH, int) or DEFAULT_GRID_WIDTH <= 0:
        raise ValueError(f"Grid width must be a positive integer, got {DEFAULT_GRID_WIDTH}")
    if not isinstance(DEFAULT_GRID_HEIGHT, int) or DEFAULT_GRID_HEIGHT <= 0:
        raise ValueError(f"Grid height must be a positive integer, got {DEFAULT_GRID_HEIGHT}")
    
    # Create data directory if missing
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Create subdirectories
    photos_dir = data_dir / "photos"
    snapshots_dir = data_dir / "snapshots"
    photos_dir.mkdir(exist_ok=True)
    snapshots_dir.mkdir(exist_ok=True)
    
    # Create events.ndjson if it does not exist
    events_file = data_dir / "events.ndjson"
    if not events_file.exists():
        events_file.touch()
    
    # Handle project.json
    project_file = data_dir / "project.json"
    project_existed = project_file.exists()
    project_created = False
    
    if project_existed and not force:
        # Read and validate existing project.json
        try:
            with open(project_file, 'r', encoding='utf-8') as f:
                json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Existing project.json contains invalid JSON: {e}. "
                "Use --force to overwrite."
            ) from e
    else:
        # Write project.json
        project_data = {
            "version": SCHEMA_VERSION,
            "project_id": DEFAULT_PROJECT_ID,
            "name": name,
            "grid": {
                "width": DEFAULT_GRID_WIDTH,
                "height": DEFAULT_GRID_HEIGHT,
                "origin": COORDINATE_ORIGIN,
                "x_direction": COORDINATE_X_DIRECTION,
                "y_direction": COORDINATE_Y_DIRECTION,
            },
            "created_at": datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        }
        
        with open(project_file, 'w', encoding='utf-8') as f:
            json.dump(project_data, f, indent=2)
            f.write('\n')
        
        project_created = True
    
    return {
        'data_dir': data_dir,
        'project_created': project_created,
        'project_existed': project_existed,
    }

