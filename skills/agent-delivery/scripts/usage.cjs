// Local DSH session accounting. Never print conversation bodies.
const fs = require('node:fs')
const path = require('node:path')
const z = require('node:zlib')
const seen = new Set()
const sessions = new Set()
const names = ['inputTokens', 'cacheReadTokens', 'cacheWriteTokens', 'outputTokens', 'totalTokens']
const total = Object.fromEntries(names.map(k => [k, 0]))
const files = process.argv.slice(2)
function fail(message) { console.error(message); process.exit(2) }
if (!files.length) fail('请逐个传入本任务的会话文件。')
let count = 0
for (const arg of files) {
  const f = path.resolve(arg)
  if (!fs.lstatSync(f).isFile()) fail('只接受普通文件')
  let bytes = fs.readFileSync(f)
  if (f.endsWith('.zstd') || f.endsWith('.zst')) {
    if (!z.zstdDecompressSync) fail('当前 Node 缺少 zstd 支持，用量未知')
    try { bytes = z.zstdDecompressSync(bytes) } catch { fail('解压失败，用量未知') }
  }
  const id = require('node:crypto').createHash('sha256').update(bytes).digest('hex')
  if (seen.has(id)) fail('同一会话被重复传入')
  seen.add(id)
  let n = 0, sessionId = null
  const sequences = new Set()
  for (const line of bytes.toString('utf8').split('\n')) {
    if (!line.trim()) continue
    let obj
    try { obj = JSON.parse(line) } catch { fail('格式不完整，用量未知') }
    if (obj?.type === 'session') {
      if (sessionId !== null || !obj.id || sessions.has(obj.id)) fail('重复会话或缺少会话身份')
      sessionId = obj.id
      sessions.add(sessionId)
    }
    if (obj?.type !== 'assistant/message') continue
    const u = obj.data?.usage
    if (!u || names.some(k => !Number.isSafeInteger(u[k]) || u[k] < 0)) fail('缺少完整用量，不能汇总')
    if (obj.seq === undefined || sequences.has(obj.seq)) fail('消息序号缺失或重复')
    sequences.add(obj.seq)
    if (names.slice(0,4).reduce((v,k)=>v+u[k],0) !== u.totalTokens) fail('当前计数口径不同，请人工核实')
    for (const k of names) total[k] += u[k]
    n++
  }
  if (files.length > 1 && !sessionId) fail("缺会话标识，禁止合并多份文件")
  if (!n) fail('没有可核实的用量')
  count += n
}
console.log(JSON.stringify({sessions:files.length, messages:count, ...total, actualCharge:null}))
