from flask import Flask, jsonify
import sqlite3
app = Flask(__name__)

def q(sql):
    c = sqlite3.connect("alerts.db")
    rows = c.execute(sql).fetchall()
    c.close()
    return rows

@app.route("/api/data")
def data():
    return jsonify(
        by_type=q("SELECT attack_type, COUNT(*) FROM alerts GROUP BY attack_type"),
        by_sev=q("SELECT severity, COUNT(*) FROM alerts GROUP BY severity"),
        top_src=q("SELECT src_ip, COUNT(*) c FROM alerts GROUP BY src_ip ORDER BY c DESC LIMIT 5"),
        over_time=q("SELECT substr(detected_ts,1,13) h, COUNT(*) FROM alerts GROUP BY h ORDER BY h"),
        recent=q("SELECT detected_ts, src_ip, dst_ip, protocol, attack_type, severity "
                 "FROM alerts ORDER BY detected_ts DESC LIMIT 10"))

PAGE = """<!doctype html><html><head><title>IDS Dashboard</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>body{font-family:sans-serif;margin:20px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:4px;font-size:13px}</style></head>
<body><h2>Intrusion Detection and Network Threat Monitoring Dashboard</h2>
<div class="grid">
<div><h4>Alerts over time (per hour)</h4><canvas id="a"></canvas></div>
<div><h4>Alerts by attack type</h4><canvas id="b"></canvas></div>
<div><h4>Top source IPs</h4><canvas id="c"></canvas></div>
<div><h4>Severity breakdown</h4><canvas id="d"></canvas></div></div>
<h4>Recent alerts</h4><table id="t"></table>
<script>
function mk(id,type,rows){new Chart(document.getElementById(id),
 {type:type,data:{labels:rows.map(r=>r[0]),datasets:[{data:rows.map(r=>r[1])}]},
 options:{plugins:{legend:{display:type=='doughnut'}}}})}
fetch('/api/data').then(r=>r.json()).then(d=>{
 mk('a','line',d.over_time);mk('b','bar',d.by_type);
 mk('c','bar',d.top_src);mk('d','doughnut',d.by_sev);
 let h='<tr><th>Time</th><th>Source IP</th><th>Dest IP</th><th>Protocol</th><th>Attack</th><th>Severity</th></tr>';
 d.recent.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>'});
 document.getElementById('t').innerHTML=h});
</script></body></html>"""

@app.route("/")
def index():
    return PAGE

app.run(port=5000)