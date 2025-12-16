# crossstitch-tracker

## Setup

### Activating the Virtual Environment

Before running the application, you need to activate the virtual environment.

#### Windows (PowerShell)
```powershell
.\env\Scripts\activate
```

#### Windows (Command Prompt)
```cmd
.\env\Scripts\activate.bat
```

#### Linux/Mac
```bash
source env/bin/activate
```

Once activated, you should see `(env)` at the beginning of your command prompt, indicating that the virtual environment is active.

## Starting a New Project

To initialize a new cross-stitch project, use the `init` command:

```bash
python -m xstitch init
```

This will create the following structure in the `data/` directory:
- `data/project.json` - Project configuration file
- `data/photos/` - Directory for project photos
- `data/snapshots/` - Directory for project snapshots
- `data/events.ndjson` - Event log file (empty initially)

### Options

**Custom Project Name:**
```bash
python -m xstitch init --name "My Project Name"
```

**Force Overwrite:**
If a project already exists and you want to overwrite it:
```bash
python -m xstitch init --force
```

**Note:** By default, `init` will not overwrite an existing `project.json` file. Use the `--force` flag if you need to recreate the project configuration.