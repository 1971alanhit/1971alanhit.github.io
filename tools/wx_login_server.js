// 微信扫码登录自助页面
// 访问 http://127.0.0.1:18888 扫码，二维码自动刷新
const http = require('http');
const fs = require('fs');
const path = require('path');
const os = require('os');

const BASE = 'https://ilinkai.weixin.qq.com';
const BOT_TYPE = '3';
const STATE_DIR = path.join(os.homedir(), '.openclaw', 'openclaw-weixin');
const ACCOUNTS_DIR = path.join(STATE_DIR, 'accounts');
const INDEX_FILE = path.join(STATE_DIR, 'accounts.json');

let current = { qrcode: null, url: null, createdAt: 0, done: false, info: null };

async function fetchJSON(url, opts) {
  const res = await fetch(url, opts);
  const txt = await res.text();
  try { return JSON.parse(txt); } catch { return { raw: txt }; }
}

async function newQR() {
  const r = await fetchJSON(`${BASE}/ilink/bot/get_bot_qrcode?bot_type=${BOT_TYPE}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ local_token_list: [] }),
  });
  current = { qrcode: r.qrcode, url: r.qrcode_img_content, createdAt: Date.now(), done: false, info: null };
  return current;
}

function normalizeId(id) {
  if (!id) return null;
  return id.replace('@im.bot', '-im-bot').replace('@im.wechat', '-im-wechat');
}

function saveAccount(accountId, token, baseUrl, userId) {
  fs.mkdirSync(ACCOUNTS_DIR, { recursive: true });
  const file = path.join(ACCOUNTS_DIR, `${accountId}.json`);
  const data = { token, savedAt: new Date().toISOString() };
  if (baseUrl) data.baseUrl = baseUrl;
  if (userId) data.userId = userId;
  fs.writeFileSync(file, JSON.stringify(data, null, 2), 'utf8');

  let idx = [];
  try { idx = JSON.parse(fs.readFileSync(INDEX_FILE, 'utf8')); } catch {}
  if (!idx.includes(accountId)) { idx.push(accountId); }
  fs.writeFileSync(INDEX_FILE, JSON.stringify(idx, null, 2), 'utf8');

  return file;
}

const PAGE = `<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>微信连接 Nimo</title>
<style>
body{font-family:-apple-system,"Segoe UI",sans-serif;background:#0f1115;color:#e6e6e6;
display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;margin:0}
.card{background:#1a1d24;border-radius:16px;padding:28px 32px;box-shadow:0 8px 40px rgba(0,0,0,.5);text-align:center;max-width:420px}
h1{font-size:20px;margin:0 0 6px;font-weight:600}
p{color:#9aa0aa;font-size:13px;margin:6px 0 18px}
img{width:280px;height:280px;background:#fff;border-radius:12px;padding:8px}
.status{margin-top:16px;font-size:14px;color:#7fd1a6;min-height:22px}
.err{color:#ff9a9a}
input{font-size:16px;padding:8px 12px;border-radius:8px;border:1px solid #333;background:#0f1115;color:#fff;width:140px;text-align:center}
button{margin-left:8px;padding:8px 16px;border-radius:8px;border:0;background:#3b82f6;color:#fff;font-size:15px;cursor:pointer}
.count{color:#5b616b;font-size:12px;margin-top:10px}
</style></head>
<body><div class="card">
<h1>连接微信</h1>
<p>用手机微信扫描下方二维码并确认</p>
<img id="qr" alt="二维码加载中">
<div class="status" id="st">正在获取二维码…</div>
<div id="verify" style="display:none;margin-top:12px">
  <input id="code" placeholder="数字" inputmode="numeric" autocomplete="off">
  <button onclick="sendCode()">提交</button>
</div>
<div class="count" id="cd"></div>
</div>
<script>
let qrcode=null, verified=false;
async function refresh(){
  document.getElementById('st').textContent='正在获取二维码…';
  const r=await fetch('/api/qr').then(x=>x.json());
  qrcode=r.qrcode;
  document.getElementById('qr').src='/api/img?t='+Date.now();
  document.getElementById('st').textContent='请扫码';
  document.getElementById('verify').style.display='none';
  poll();
}
async function poll(){
  if(!qrcode) return;
  try{
    const r=await fetch('/api/status?qrcode='+encodeURIComponent(qrcode)+(verified?'&verify='+encodeURIComponent(verified):'')).then(x=>x.json());
    const st=document.getElementById('st');
    if(r.status==='wait'){ st.textContent='等待扫码…'; }
    else if(r.status==='scaned'){ st.textContent='已扫描，正在验证…'; }
    else if(r.status==='need_verifycode'){ st.textContent='请输入手机微信显示的验证数字'; document.getElementById('verify').style.display='block'; }
    else if(r.status==='confirmed'){
      st.textContent='✅ 连接成功！可以关闭此页面';
      st.className='status';
      document.getElementById('verify').style.display='none';
      return;
    }
    else if(r.status==='expired'||r.status==='invalid'){
      st.textContent='二维码已过期，正在刷新…';
      await refresh(); return;
    }
    else if(r.status==='error'){ st.textContent='出错：'+r.message; st.className='status err'; return; }
  }catch(e){}
  setTimeout(poll,2000);
}
function sendCode(){
  const v=document.getElementById('code').value.trim();
  if(v){ verified=v; document.getElementById('verify').style.display='none'; }
}
refresh();
</script></body></html>`;

const server = http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://127.0.0.1');
  try {
    if (u.pathname === '/') {
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      return res.end(PAGE);
    }
    if (u.pathname === '/api/qr') {
      const q = await newQR();
      res.writeHead(200, { 'Content-Type': 'application/json' });
      return res.end(JSON.stringify({ qrcode: q.qrcode, url: q.url }));
    }
    if (u.pathname === '/api/img') {
      const url = current.url;
      if (!url) { res.writeHead(404); return res.end('no qr'); }
      // 用 Google Chart 之类的在线生成会泄露；改为本地生成 PNG
      const png = await qrPng(url);
      res.writeHead(200, { 'Content-Type': 'image/png', 'Cache-Control': 'no-store' });
      return res.end(png);
    }
    if (u.pathname === '/api/status') {
      const qrcode = u.searchParams.get('qrcode');
      const verify = u.searchParams.get('verify');
      if (!qrcode) { res.writeHead(400); return res.end('{}'); }
      let ep = `${BASE}/ilink/bot/get_qrcode_status?qrcode=${encodeURIComponent(qrcode)}`;
      if (verify) ep += `&verify_code=${encodeURIComponent(verify)}`;
      let r;
      try { r = await fetchJSON(ep, { signal: AbortSignal.timeout(20000) }); }
      catch { r = { status: 'wait' }; }

      if (r.status === 'confirmed' && r.ilink_bot_id) {
        const id = normalizeId(r.ilink_bot_id);
        const f = saveAccount(id, r.bot_token, r.baseurl || BASE, r.ilink_user_id);
        current.done = true;
        current.info = { accountId: id, file: f };
        console.log('[confirmed] saved', f);
      }
      res.writeHead(200, { 'Content-Type': 'application/json' });
      return res.end(JSON.stringify(r));
    }
    if (u.pathname === '/api/done') {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      return res.end(JSON.stringify({ done: current.done, info: current.info }));
    }
    res.writeHead(404); res.end('not found');
  } catch (e) {
    res.writeHead(500, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'error', message: String(e) }));
  }
});

// 本地生成二维码 PNG：使用 qrcode 模块（若不可用则回退到调用 python）
let qrLib = null;
try { qrLib = require('qrcode'); } catch {}

async function qrPng(text) {
  if (qrLib) {
    return await qrLib.toBuffer(text, { type: 'png', width: 560, margin: 1 });
  }
  const { execFileSync } = require('child_process');
  const tmp = path.join(os.tmpdir(), `qr_${Date.now()}.png`);
  execFileSync('py', ['-3.11', path.join(__dirname, 'make_qr.py'), text, tmp]);
  const buf = fs.readFileSync(tmp);
  try { fs.unlinkSync(tmp); } catch {}
  return buf;
}

server.listen(18888, '0.0.0.0', () => {
  const nets = os.networkInterfaces();
  const ips = [];
  for (const k of Object.keys(nets)) {
    for (const n of nets[k] || []) {
      if (n.family === 'IPv4' && !n.internal) ips.push(n.address);
    }
  }
  console.log('READY http://127.0.0.1:18888');
  ips.forEach(ip => console.log('LAN  http://' + ip + ':18888'));
});
