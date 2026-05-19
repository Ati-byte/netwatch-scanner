# NetWatch Scanner

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-black)

Modern, multi-threaded TCP network scanner with colorful terminal output, banner grabbing, and JSON/CSV export support.

> Use only on systems and networks you own or have explicit permission to assess.

## Features

- Scan single IPs, CIDR blocks, IP ranges, or comma-separated target lists
- Scan single ports, port lists, and port ranges
- Fast TCP connect scanning with configurable worker threads
- Optional banner grabbing for open services
- Rich, colorful table output in the terminal
- JSON and CSV result export
- Argparse-powered CLI with clear validation
- Windows and Linux compatible
- Modular `src/` package layout
- Unit tests, Ruff linting, and GitHub Actions CI

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install as a local package:

```bash
pip install .
netwatch-scanner --version
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```bash
netwatch-scanner --targets 192.168.1.10 --ports 22,80,443
```

CIDR scan:

```bash
netwatch-scanner -t 192.168.1.0/24 -p 1-1024 -w 200
```

IP range with banner grabbing:

```bash
netwatch-scanner -t 10.0.0.1-10.0.0.50 -p 20-1000 --banner --timeout 0.7
```

Multiple targets and port expressions:

```bash
netwatch-scanner -t 192.168.1.5,192.168.1.10 -p 22,80,443,8000-8100
```

Export JSON or CSV reports:

```bash
netwatch-scanner -t 127.0.0.1 -p 22,80,443 --format json --output results.json
netwatch-scanner -t 127.0.0.1 -p 22,80,443 --format csv --output results.csv
```

## Screenshots

![NetWatch Scanner terminal output](screenshots/terminal-output.svg)

## Technologies

- Python 3.10+
- Standard library networking: `socket`, `ssl`, `concurrent.futures`, `ipaddress`
- Rich for terminal UI
- Argparse for CLI parsing
- Unittest for automated tests
- Ruff for linting
- GitHub Actions for CI

## Example Output

```text
+-------------------------------------------------+
| NetWatch Scanner                                |
| Targets: 1  Ports: 3  Threads: 100  Banner: on |
+-------------------------------------------------+

             Open Ports (2) - 0.04s
+-----------------------------------------------+
| Host      | Port | Service | Banner           |
|-----------+------+---------+------------------|
| 127.0.0.1 |   80 | http    | nginx/1.24.0     |
| 127.0.0.1 |  443 | https   | HTTP/1.1 200 OK  |
+-----------------------------------------------+
```

## CLI Options

| Option | Description |
| --- | --- |
| `-t`, `--targets` | Required. IP, CIDR, IP range, or comma-separated targets |
| `-p`, `--ports` | Port, port list, or port range. Default: `1-1024` |
| `-w`, `--workers` | Worker thread count. Default: `100` |
| `--timeout` | Socket timeout in seconds. Default: `1.0` |
| `-b`, `--banner` | Enable banner grabbing |
| `-f`, `--format` | Output format: `table`, `json`, `csv`. Default: `table` |
| `-o`, `--output` | Write JSON/CSV results to a file |
| `--no-color` | Disable colored terminal output |
| `--version` | Show version information |

## Linux Notes

- Lower `--timeout` can speed up scans on reliable local networks.
- Increase `--workers` based on system capacity for larger scans.
- TCP connect scanning does not require root privileges.
- For very high concurrency, check the file descriptor limit:

```bash
ulimit -n
```

## Test

Projede standart `unittest` testleri bulunur; ek test bagimliligi gerekmez.

```bash
python -m pip install -e ".[dev]"
python -m ruff check .
python -m unittest discover -v
python -m compileall src tests
```

## Project Structure

```text
README.md
requirements.txt
screenshots/
docs/
src/
  network_scanner/
    cli.py
    scanner.py
    targets.py
    ports.py
    output.py
    exporters.py
    exceptions.py
tests/
```

## Roadmap

- Deeper service-specific protocol probes
- Optional progress summary and scan metrics
- Docker image ve release workflow

## License

MIT License. See [LICENSE](LICENSE).
