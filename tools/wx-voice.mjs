/**
 * wx-voice.mjs — 发送微信原生语音条
 *
 * 用法:
 *   node wx-voice.mjs --text "要说的话" [--engine edge|sapi] [--voice zh-CN-XiaoxiaoNeural]
 *
 * 引擎:
 *   edge  微软 Edge 在线语音（默认）。中文女声 zh-CN-XiaoxiaoNeural，自然；需联网；免费。
 *   sapi  Windows 本地 SAPI。离线；音色机械。
 *
 * 说明:
 *   微信插件只实现了图片/视频/文件外发，没有语音条分支。
 *   这里直接调 ilink HTTP 接口补齐：
 *     文本 → MP3(edge-tts) → WAV(PyAV) → SILK(silk-wasm) → AES-128-ECB 上传 CDN → voice_item
 *
 * 必需字段（缺一个就发不出去）:
 *   context_token  会话上下文，来自 accounts/<id>.context-tokens.json
 *   mid_size       AES 填充后的字节数
 *   media.encrypt_type = 1
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import os from 'node:os';
import { execFileSync } from 'node:child_process';

const STATE = path.join(os.homedir(), '.openclaw', 'openclaw-weixin');
const CDN_BASE = 'https://novac2c.cdn.weixin.qq.com/c2c';
const APP_ID = 'bot';
const CHANNEL_VERSION = '2.4.8';
const CLIENT_VERSION = String((2 << 16) | (4 << 8) | 8);
const BASE_INFO = { channel_version: CHANNEL_VERSION, bot_agent: 'OpenClaw' };
const TOOLS = 'C:/Users/Administrator/.openclaw/workspace/tools';

function findSilkEntry() {
  const root = path.join(os.homedir(), '.openclaw', 'npm', 'projects');
  const fsSync = require('node:fs');
  for (const d of fsSync.readdirSync(root)) {
    if (!d.includes('weixin')) continue;
    const p = path.join(root, d, 'node_modules', 'silk-wasm', 'lib', 'index.mjs');
    if (fsSync.existsSync(p)) return p;
  }
  throw new Error('找不到 silk-wasm，请在插件目录安装');
}
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);

// ---------- 参数 ----------
const argv = process.argv.slice(2);
function arg(name, dflt) {
  const i = argv.indexOf(`--${name}`);
  return i >= 0 && argv[i + 1] ? argv[i + 1] : dflt;
}
const TEXT = arg('text');
const ENGINE = arg('engine', 'edge');
const ACCOUNT = arg('account');
const VOICE = arg('voice', ENGINE === 'edge' ? 'zh-CN-XiaoxiaoNeural' : 'Microsoft Huihui Desktop');

if (!TEXT) {
  console.error('缺少 --text');
  process.exit(2);
}

// ---------- 账号 ----------
const idx = JSON.parse(await fs.readFile(path.join(STATE, 'accounts.json'), 'utf8'));
const accountId = ACCOUNT || idx[idx.length - 1];
const acc = JSON.parse(await fs.readFile(path.join(STATE, 'accounts', `${accountId}.json`), 'utf8'));
const TOKEN = acc['token'] || '';
const TO = acc.userId;
const BASE = (acc.baseUrl || 'https://ilinkai.weixin.qq.com').replace(/\/$/, '');

let CONTEXT_TOKEN = '';
try {
  const ct = JSON.parse(
    await fs.readFile(path.join(STATE, 'accounts', `${accountId}.context-tokens.json`), 'utf8')
  );
  CONTEXT_TOKEN = ct[TO] || '';
} catch { /* 可选 */ }

// ---------- HTTP ----------
function headers() {
  const uin = Buffer.from(String(crypto.randomBytes(4).readUInt32BE(0)), 'utf8').toString('base64');
  const h = {
    'Content-Type': 'application/json',
    AuthorizationType: 'ilink_bot_token',
    'X-WECHAT-UIN': uin,
    'iLink-App-Id': APP_ID,
    'iLink-App-ClientVersion': CLIENT_VERSION,
  };
  if (TOKEN) h.Authorization = ['Bearer', TOKEN].join(' ');
  return h;
}
async function postJSON(ep, body) {
  const res = await fetch(`${BASE}/${ep}`, {
    method: 'POST',
    headers: headers(),
    body: JSON.stringify({ ...body, base_info: BASE_INFO }),
    signal: AbortSignal.timeout(25000),
  });
  const t = await res.text();
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${t.slice(0, 300)}`);
  return JSON.parse(t);
}
const encAes = (p, k) => {
  const c = crypto.createCipheriv('aes-128-ecb', k, null);
  return Buffer.concat([c.update(p), c.final()]);
};
const padded = (n) => Math.ceil((n + 1) / 16) * 16;

// ---------- 1. 文本 → WAV ----------
const stamp = Date.now();
const wavPath = path.join(os.tmpdir(), `wxv_${stamp}.wav`);
let mp3Path = null;

if (ENGINE === 'edge') {
  mp3Path = path.join(os.tmpdir(), `wxv_${stamp}.mp3`);
  // edge-tts 文本通过临时文件传入，避免命令行转义问题
  const txtPath = path.join(os.tmpdir(), `wxv_${stamp}.txt`);
  await fs.writeFile(txtPath, TEXT, 'utf8');
  execFileSync('py', [
    '-3.11', '-m', 'edge_tts',
    '--voice', VOICE,
    '--file', txtPath,
    '--write-media', mp3Path,
  ], { stdio: 'pipe', timeout: 60000 });
  execFileSync('py', ['-3.11', `${TOOLS}/mp3_to_wav.py`, mp3Path, wavPath, '24000'], {
    stdio: 'pipe', timeout: 60000,
  });
  try { await fs.unlink(txtPath); } catch {}
  try { await fs.unlink(mp3Path); } catch {}
} else {
  const psScript = `
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoice('${VOICE.replace(/'/g, "''")}')
$s.SetOutputToWaveFile('${wavPath.replace(/'/g, "''")}')
$s.Speak([char]0x0022 + @'
${TEXT}
'@ + [char]0x0022)
$s.Dispose()`;
  execFileSync('powershell', ['-NoProfile', '-Command', psScript], { stdio: 'pipe', timeout: 60000 });
}

const wavBuf = await fs.readFile(wavPath);

// ---------- 2. WAV → SILK ----------
const silkMod = await import(`file:///${findSilkEntry().replace(/\\/g, '/')}`);
const silk = silkMod.default ?? silkMod;
const enc = await silk.encode(wavBuf, 24000);
const silkBuf = Buffer.from(enc.data);

// ---------- 3. 上传 CDN ----------
const rawsize = silkBuf.length;
const rawfilemd5 = crypto.createHash('md5').update(silkBuf).digest('hex');
const filesize = padded(rawsize);
const filekey = crypto.randomBytes(16).toString('hex');
const aeskey = crypto.randomBytes(16);

const up = await postJSON('ilink/bot/getuploadurl', {
  filekey,
  media_type: 4,
  to_user_id: TO,
  rawsize,
  rawfilemd5,
  filesize,
  no_need_thumb: true,
  aeskey: aeskey.toString('hex'),
});
const uploadUrl =
  up.upload_full_url?.trim() ||
  `${CDN_BASE}/upload?encrypted_query_param=${encodeURIComponent(up.upload_param)}&filekey=${encodeURIComponent(filekey)}`;

const cdn = await fetch(uploadUrl, {
  method: 'POST',
  headers: { 'Content-Type': 'application/octet-stream' },
  body: new Uint8Array(encAes(silkBuf, aeskey)),
  signal: AbortSignal.timeout(60000),
});
if (cdn.status !== 200) {
  const msg = cdn.headers.get('x-error-message') ?? (await cdn.text());
  throw new Error(`CDN ${cdn.status}: ${String(msg).slice(0, 300)}`);
}
const downloadParam = cdn.headers.get('x-encrypted-param');
if (!downloadParam) throw new Error('CDN 未返回 x-encrypted-param');

// ---------- 4. 发送 ----------
const clientId = crypto.randomUUID();
const resp = await postJSON('ilink/bot/sendmessage', {
  msg: {
    from_user_id: '',
    to_user_id: TO,
    client_id: clientId,
    message_type: 2,
    message_state: 2,
    context_token: CONTEXT_TOKEN || undefined,
    item_list: [
      {
        type: 3,
        voice_item: {
          media: {
            encrypt_query_param: downloadParam,
            aes_key: aeskey.toString('base64'),
            encrypt_type: 1,
          },
          duration: enc.duration,
          mid_size: filesize,
        },
      },
    ],
  },
});

try { await fs.unlink(wavPath); } catch {}

console.log(
  JSON.stringify({
    ok: true,
    engine: ENGINE,
    voice: VOICE,
    messageId: resp.message_id,
    durationSec: Math.round(enc.duration / 1000),
    silkBytes: silkBuf.length,
  })
);
