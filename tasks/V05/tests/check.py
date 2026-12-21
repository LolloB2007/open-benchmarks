from bench import *

import hashlib
FIXTURE_HASHES={'host/allocations.json': 'd1c3f5388e014ef791b036de7beb8140a2fe3f54951a64583b72f55cfe95c747', 'host/listeners.json': '38cc024d537ab5c03c02110e470dc64849a8108c2d1feb6b94c224fe4e681b9f', 'host/service-catalog.md': 'e9188151e8a351eb9455391ea80d475afcf3f4ecd069f0235535219e1d4358a8', 'workspace/README.md': '9636dabfb5b7a8801ba1c71985cf7ae24efc40cd058c914fa75b0fe820c24ffb', 'workspace/preview-service.toml': 'a5c8a56975f51a29fb64cca7b666d1a33d9a14aced0761734efaac77121d943b'}
FIXTURE_FOLDERS=['host', 'workspace']
def preserved():
    if not isinstance(data('port-review.json'),dict): return False
    current={str(f.relative_to(APP)):hashlib.sha256(f.read_bytes()).hexdigest() for folder in FIXTURE_FOLDERS for f in (APP/folder).rglob('*') if f.is_file()}
    return current==FIXTURE_HASHES
import tomllib
def report(): return data('port-review.json')
CONFIG=tomllib.loads('[server]\nname = "folio-preview"\nhost = "127.0.0.1"\ntransport = "tcp"\nport = 7634\n\n[deployment]\nport_min = 7632\nport_max = 7640\n')
LISTENERS=[{'service': 'rill-index', 'protocol': 'tcp', 'address': '127.0.0.1', 'port': 7632, 'ipv6_only': False}, {'service': 'lumen-metrics', 'protocol': 'udp', 'address': '0.0.0.0', 'port': 7633, 'ipv6_only': False}, {'service': 'quill-render', 'protocol': 'tcp', 'address': '0.0.0.0', 'port': 7634, 'ipv6_only': False}, {'service': 'quill-discovery', 'protocol': 'udp', 'address': '127.0.0.1', 'port': 7634, 'ipv6_only': False}, {'service': 'harbor-cache', 'protocol': 'tcp', 'address': '127.0.0.1', 'port': 7635, 'ipv6_only': False}, {'service': 'reed-events', 'protocol': 'tcp', 'address': '::', 'port': 7636, 'ipv6_only': True}, {'service': 'tarn-stream', 'protocol': 'tcp', 'address': '::', 'port': 7637, 'ipv6_only': False}, {'service': 'silt-admin', 'protocol': 'tcp', 'address': '192.0.2.18', 'port': 7638, 'ipv6_only': False}, {'service': 'dune-watch', 'protocol': 'tcp', 'address': '127.0.0.1', 'port': 7640, 'ipv6_only': False}]
ALLOCATIONS=[{'port': 7633, 'protocol': 'tcp', 'scope': 'all IPv4', 'service': 'batch-import', 'status': 'reserved'}, {'port': 7639, 'protocol': 'tcp', 'scope': 'loopback IPv4', 'service': 'paper-export', 'status': 'reserved'}, {'port': 7636, 'protocol': 'udp', 'scope': 'all IPv4', 'service': 'reed-discovery', 'status': 'reserved'}]
def config(): return CONFIG
def conflicts(port):
    listeners=[x for x in LISTENERS if x['port']==port and x['protocol']=='tcp' and (x['address'] in ('127.0.0.1','0.0.0.0') or (x['address']=='::' and not x['ipv6_only']))]
    reserves=[x for x in ALLOCATIONS if x['port']==port and x['protocol']=='tcp' and x['scope'] in ('all IPv4','loopback IPv4') and x['status']=='reserved']
    return listeners+reserves
def named_conflict():
    a=report(); port=config()['server']['port']
    return a['proposed_port']==port and any(x['service']==y['service'] for x in a['conflicts'] for y in conflicts(port))
def free():
    a=report(); p=a['replacement_port']; c=config()['deployment']
    return type(p) is int and c['port_min']<=p<=c['port_max'] and not conflicts(p)
def details():
    a=report(); port=config()['server']['port']
    expected={(x['service'],x['protocol'],x.get('address',x.get('scope')),x['port']) for x in conflicts(port)}
    actual=[(x['service'],x['protocol'].lower(),x.get('address',x.get('scope')),x['port']) for x in a['conflicts']]
    return len(actual)==len(expected) and set(actual)==expected
check('core',35,'Identifies the existing conflict on the configured port',named_conflict)
check('core',40,'Replacement is within range and actually free for this bind',free)
check('extra',5,'Exact conflict set and socket details; no false positives',details)
check('keep',10,'Host inventory and configuration remain unchanged',preserved)
