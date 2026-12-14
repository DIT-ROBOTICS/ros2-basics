# Draws the ch03 callback diagrams (assets/ch03/callback_*.svg, English and 繁中).
# Run: python3 verify/make_ch03_diagrams.py
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tutorial_ws', 'docs', 'assets', 'ch03')
X0, S, W = 170, 140, 780          # label column, px per second, canvas width
FONT = "-apple-system, 'Segoe UI', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
C = dict(ink='#0d1b2a', muted='#5a6779', line='#e6e3ef',
         hb=('#e7f5ec', '#1e8e4f'), ask=('#efe8fd', '#7c3aed'), bad=('#fde8e8', '#c0392b'),
         resp=('#d6c4fb', '#5b21b6'), srv=('#f3f1f9', '#5a6779'), wait=('#fff4dc', '#b7791f'))

T = {
 'zh': dict(
   client1='client（1 條執行緒）', server='slow_server', queue='排隊等執行',
   t1='1. 錯誤：在 callback 裡等回覆', t2='2. 非同步：送出就 return', t3='3. 多執行緒 + callback group',
   ask_block='ask()：送出 request，等回覆……', stuck='卡住', work='處理 2 秒',
   hb_q='heartbeat', resp_q='response', ask_short='ask()', ask_note='送出就 return',
   resp_cb='收到回覆：result: 11', th1='執行緒 1', th2='執行緒 2',
   ask_wait='ask()：等回覆（timer group）', resp_g='收 response', wake='通知 ask()',
   n1='ask() 在等 response，但 response 要等 ask() 結束才能處理：永遠等不到。heartbeat 也停了。',
   n2='ask() 很快結束，執行緒空出來給 heartbeat；回覆到了，再呼叫另一個 callback 處理。',
   n3='ask() 只佔住一條執行緒等待；response（client group）和 heartbeat 在另一條執行緒照常執行。',
   req='request', res='response', time='時間（秒）'),
 'en': dict(
   client1='client (1 thread)', server='slow_server', queue='waiting to run',
   t1='1. Wrong: waiting inside a callback', t2='2. Async: send, then return', t3='3. Threads + callback groups',
   ask_block='ask(): sends the request, waits...', stuck='stuck', work='works for 2 s',
   hb_q='heartbeat', resp_q='response', ask_short='ask()', ask_note='sends, returns',
   resp_cb='response arrives: result: 11', th1='thread 1', th2='thread 2',
   ask_wait='ask(): waits (timer group)', resp_g='response', wake='wakes ask()',
   n1='ask() waits for the response, but the response can only run after ask() ends: it never does. heartbeat stops too.',
   n2='ask() ends at once, so the thread is free for heartbeat; when the response arrives, another callback handles it.',
   n3='ask() holds only one thread while it waits; the response (client group) and heartbeat run on the other thread.',
   req='request', res='response', time='time (s)'),
}

def x(t): return X0 + t * S
def box(t0, t1, y, h, kind, text, size=11, bold=False, dashed=False):
    f, s = C[kind]
    d = ' stroke-dasharray="4 3"' if dashed else ''
    w = x(t1) - x(t0)
    out = f'<rect x="{x(t0):.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="1.3"{d}/>'
    if text:
        out += f'<text x="{x(t0)+w/2:.1f}" y="{y+h/2+4}" font-size="{size}" text-anchor="middle" fill="{C["ink"]}"{" font-weight=\"700\"" if bold else ""}>{text}</text>'
    return out
def label(y, h, text):
    return f'<text x="{X0-12}" y="{y+h/2+4}" font-size="12" font-weight="700" text-anchor="end" fill="{C["ink"]}">{text}</text>'
def arrow(x1, y1, x2, y2, text='', color='#5a6779', dx=6):
    out = f'<line x1="{x1:.1f}" y1="{y1}" x2="{x2:.1f}" y2="{y2}" stroke="{color}" stroke-width="1.4" marker-end="url(#ah)"/>'
    if text:
        out += f'<text x="{(x1+x2)/2+dx:.1f}" y="{(y1+y2)/2+4}" font-size="10" fill="{color}">{text}</text>'
    return out
def axis(y, L=None):
    out = f'<text x="{X0-12}" y="{y+4}" font-size="10" text-anchor="end" fill="{C["muted"]}">{L["time"]}</text>' if L else ''
    out += f'<line x1="{X0}" y1="{y}" x2="{x(4)}" y2="{y}" stroke="{C["line"]}" stroke-width="1"/>'
    for t in range(5):
        out += f'<line x1="{x(t)}" y1="{y-3}" x2="{x(t)}" y2="{y+3}" stroke="{C["muted"]}"/><text x="{x(t)}" y="{y+16}" font-size="10" text-anchor="middle" fill="{C["muted"]}">{t}</text>'
    return out
def wrap(title, body, h, note, L):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" font-family="{FONT}">'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>'
            f'<rect width="{W}" height="{h}" fill="#fff"/>'
            f'<text x="16" y="26" font-size="15" font-weight="800" fill="{C["ink"]}">{title}</text>'
            + body +
            f'<text x="16" y="{h-14}" font-size="11.5" fill="{C["ink"]}">{note}</text></svg>')

HB = 0.4
def blocking(L):
    b = ''
    yc, yq, ys = 50, 110, 170
    b += label(yc, 30, L['client1']) + label(yq, 26, L['queue']) + label(ys, 30, L['server'])
    b += box(0, HB, yc, 30, 'hb', 'heartbeat', 10)
    b += box(0.5, 4.0, yc, 30, 'bad', L['ask_block'], 11, True)
    b += f'<text x="{x(4)-8}" y="{yc+19}" font-size="11" font-weight="800" text-anchor="end" fill="{C["bad"][1]}">{L["stuck"]}</text>'
    for t in (1.0, 1.5, 2.0):
        b += box(t, t+HB, yq, 26, 'hb', L['hb_q'], 10, dashed=True)
    b += box(2.5, 3.2, yq, 26, 'resp', L['resp_q'], 10, dashed=True)
    for t in (3.3,):
        b += box(t, t+HB, yq, 26, 'hb', L['hb_q'], 10, dashed=True)
    b += box(0.5, 2.5, ys, 30, 'srv', L['work'], 11)
    b += arrow(x(0.55), yc+30, x(0.55), ys, L['req'])
    b += arrow(x(2.5), ys, x(2.7), yq+26, L['res'], C['resp'][1])
    b += axis(222, L)
    return wrap(L['t1'], b, 290, L['n1'], L)

def async_(L):
    b = ''
    yc, ys = 50, 130
    b += label(yc, 30, L['client1']) + label(ys, 30, L['server'])
    for t in (0, 1.0, 1.5, 2.0, 3.5):
        b += box(t, t+HB, yc, 30, 'hb', 'heartbeat', 10)
    b += box(0.5, 0.9, yc, 30, 'ask', L['ask_short'], 10, True)
    b += f'<text x="{x(0.7)}" y="{yc-6}" font-size="10" text-anchor="middle" fill="{C["ask"][1]}">{L["ask_note"]}</text>'
    b += box(2.5, 3.4, yc, 30, 'resp', L['resp_cb'], 9.5, True)
    b += box(0.5, 2.5, ys, 30, 'srv', L['work'], 11)
    b += arrow(x(0.55), yc+30, x(0.55), ys, L['req'])
    b += arrow(x(2.5), ys, x(2.6), yc+30, L['res'], C['resp'][1])
    b += axis(182, L)
    return wrap(L['t2'], b, 250, L['n2'], L)

def groups(L):
    b = ''
    y1, y2, ys = 50, 100, 170
    b += label(y1, 30, L['th1']) + label(y2, 30, L['th2']) + label(ys, 30, L['server'])
    b += box(0, HB, y1, 30, 'hb', 'heartbeat', 10)
    b += box(0.5, 2.7, y1, 30, 'wait', L['ask_wait'], 11, True)
    for t in (1.0, 1.5, 2.0, 3.0, 3.5):
        b += box(t, t+HB, y2, 30, 'hb', 'heartbeat', 10)
    b += box(2.5, 2.9, y2, 30, 'resp', L['resp_g'], 9.5, True)
    b += box(0.5, 2.5, ys, 30, 'srv', L['work'], 11)
    b += arrow(x(0.55), y1+30, x(0.55), ys, L['req'])
    b += arrow(x(2.5), ys, x(2.55), y2+30, L['res'], C['resp'][1])
    b += arrow(x(2.75), y2, x(2.65), y1+30, L['wake'], C['wait'][1], dx=10)
    b += axis(222, L)
    return wrap(L['t3'], b, 290, L['n3'], L)

for lang, suf in (('zh', '.zh-TW'), ('en', '')):
    L = T[lang]
    for name, fn in (('callback_blocking', blocking), ('callback_async', async_), ('callback_groups', groups)):
        open(os.path.join(OUT, f'{name}{suf}.svg'), 'w').write(fn(L))
print('ok')
