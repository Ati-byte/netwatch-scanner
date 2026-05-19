# Usage Guide

NetWatch Scanner supports single IPs, CIDR ranges, explicit IP ranges, port lists, port ranges, banner grabbing, and JSON/CSV export.

## Targets

```bash
netwatch-scanner -t 192.168.1.10 -p 22,80,443
netwatch-scanner -t 192.168.1.0/24 -p 1-1024
netwatch-scanner -t 10.0.0.1-10.0.0.25 -p 20-1000
```

## Banner Grabbing

```bash
netwatch-scanner -t 127.0.0.1 -p 22,80,443 --banner
```

## Exporting Results

```bash
netwatch-scanner -t 127.0.0.1 -p 22,80,443 --format json --output results.json
netwatch-scanner -t 127.0.0.1 -p 22,80,443 --format csv --output results.csv
```

## Performance Tips

- Increase `--workers` for larger target sets.
- Lower `--timeout` on reliable local networks.
- Keep scans limited to systems you own or have permission to test.
