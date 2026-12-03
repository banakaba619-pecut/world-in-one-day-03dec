#!/usr/bin/env python3
"""Generate 42 SVG mini-scene thumbnails (one per ALSO-list story) + world map.
Each thumb: 96x60 viewBox, distinct sky/ground palette + one scene motif drawn in
code + red number badge. No text inside except the badge number (figures live in
the row headline text, where they stay legible). Output: design/thumbs/tNN.svg
and design/svg/world-map.svg
"""
import os, math

OUT = os.path.expanduser("~/workspace/news-image-20261203-v2/design/thumbs")
SVGDIR = os.path.expanduser("~/workspace/news-image-20261203-v2/design/svg")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SVGDIR, exist_ok=True)

NAVY="#12263F"; RED="#C8102E"; CREAM="#F5EFE0"; TEAL="#1F7A6B"; GOLD="#D9A441"

def badge(n):
    return (f'<circle cx="11" cy="10" r="9" fill="{RED}"/>'
            f'<text x="11" y="14" font-family="Arial,Helvetica,sans-serif" font-size="11" '
            f'font-weight="bold" fill="#fff" text-anchor="middle">{n}</text>')

def thumb(n, sky, ground, inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 60" width="96" height="60">'
            f'<rect width="96" height="60" fill="{sky}"/>'
            f'<rect y="42" width="96" height="18" fill="{ground}"/>'
            f'{inner}{badge(n)}</svg>')

def building(x, y, w, h, col, win="#F5EFE0"):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
    for i in range(max(1, w // 10)):
        for j in range(max(1, h // 14)):
            s += (f'<rect x="{x+3+i*10}" y="{y+4+j*14}" width="5" height="7" '
                  f'fill="{win}" opacity="0.85"/>')
    return s

def flag(x, y, h, col):
    return (f'<rect x="{x}" y="{y}" width="2" height="{h}" fill="#3A3A3A"/>'
            f'<rect x="{x+2}" y="{y}" width="12" height="8" fill="{col}"/>')

def chart(x, y, w, h, pts, col):
    p = " ".join(f"{x+i*(w/(len(pts)-1))},{y+h-v*h}" for i, v in enumerate(pts))
    return f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'

def person(x, y, col, s=1.0):
    return (f'<circle cx="{x}" cy="{y}" r="{4*s}" fill="{col}"/>'
            f'<rect x="{x-3*s}" y="{y+4*s}" width="{6*s}" height="{10*s}" rx="2" fill="{col}"/>'
            f'<rect x="{x-3*s}" y="{y+14*s}" width="2.5" height="{8*s}" fill="#222"/>'
            f'<rect x="{x+1*s}" y="{y+14*s}" width="2.5" height="{8*s}" fill="#222"/>')

# motif builders: each returns inner SVG for its story
def m_parliament():
    return ('<rect x="28" y="18" width="40" height="24" fill="#8C6D3F"/>'
            '<polygon points="24,18 48,8 72,18" fill="#6E542E"/>'
            '<rect x="32" y="24" width="4" height="18" fill="#F5EFE0"/>'
            '<rect x="44" y="24" width="4" height="18" fill="#F5EFE0"/>'
            '<rect x="56" y="24" width="4" height="18" fill="#F5EFE0"/>'
            '<rect x="64" y="24" width="4" height="18" fill="#F5EFE0"/>')

def m_flags2():
    return flag(30, 12, 30, "#C8102E") + flag(58, 12, 30, "#1F4E79") + \
        '<rect x="20" y="40" width="56" height="3" fill="#5A4632"/>'

def m_umbrella():
    return ('<path d="M18 34 A30 30 0 0 1 78 34 Z" fill="#C8102E"/>'
            '<path d="M48 34 L48 46 Q48 52 42 52" fill="none" stroke="#3A3A3A" stroke-width="3"/>'
            '<circle cx="48" cy="20" r="4" fill="#D9A441"/>'
            '<circle cx="30" cy="28" r="3" fill="#D9A441"/>'
            '<circle cx="66" cy="28" r="3" fill="#D9A441"/>')

def m_summit():
    return ('<ellipse cx="48" cy="40" rx="30" ry="8" fill="#6E542E"/>'
            '<ellipse cx="48" cy="36" rx="30" ry="8" fill="#8C6D3F"/>'
            + flag(24, 8, 26, "#2E7D32") + flag(70, 8, 26, "#1565C0")
            + '<circle cx="40" cy="26" r="4" fill="#333"/><circle cx="56" cy="26" r="4" fill="#333"/>')

def m_refinery():
    return ('<rect x="22" y="16" width="8" height="26" fill="#9AA0A6"/>'
            '<rect x="34" y="10" width="8" height="32" fill="#7A7F85"/>'
            '<rect x="46" y="20" width="26" height="22" fill="#5A4632"/>'
            '<circle cx="38" cy="8" r="3" fill="#E8590C"/>'
            '<path d="M38 2 L41 8 L35 8 Z" fill="#F59F00"/>')

def m_vote():
    return ('<rect x="22" y="14" width="22" height="28" fill="#1F7A6B"/>'
            '<rect x="50" y="26" width="22" height="16" fill="#C8102E"/>'
            '<text x="33" y="12" font-family="Arial" font-size="8" fill="#fff" text-anchor="middle">363</text>'
            '<text x="61" y="24" font-family="Arial" font-size="8" fill="#fff" text-anchor="middle">166</text>')

def m_pentagon():
    return ('<polygon points="48,8 78,28 66,50 30,50 18,28" fill="#5B6770"/>'
            '<polygon points="48,20 62,30 57,42 39,42 34,30" fill="#F5EFE0"/>'
            '<rect x="46" y="28" width="4" height="10" fill="#C8102E"/>')

def m_gate():
    return ('<rect x="26" y="14" width="6" height="28" fill="#8C6D3F"/>'
            '<rect x="64" y="14" width="6" height="28" fill="#8C6D3F"/>'
            '<rect x="26" y="12" width="44" height="5" fill="#6E542E"/>'
            '<rect x="32" y="20" width="32" height="22" fill="#C8102E" opacity="0.25"/>'
            + flag(48, 2, 12, "#B71C1C"))

def m_court():
    return ('<polygon points="22,20 48,8 74,20" fill="#6E542E"/>'
            '<rect x="26" y="20" width="6" height="22" fill="#F5EFE0"/>'
            '<rect x="45" y="20" width="6" height="22" fill="#F5EFE0"/>'
            '<rect x="64" y="20" width="6" height="22" fill="#F5EFE0"/>'
            '<rect x="22" y="42" width="52" height="3" fill="#6E542E"/>')

def m_mic():
    return (building(58, 16, 26, 26, "#5B6770")
            + '<rect x="18" y="18" width="6" height="16" rx="3" fill="#333"/>'
            '<rect x="20" y="34" width="2" height="8" fill="#333"/>'
            '<circle cx="21" cy="14" r="7" fill="none" stroke="#C8102E" stroke-width="2"/>')

def m_eye():
    return ('<path d="M14 28 Q48 6 82 28 Q48 50 14 28 Z" fill="#F5EFE0"/>'
            '<circle cx="48" cy="28" r="10" fill="#12263F"/>'
            '<circle cx="48" cy="28" r="4" fill="#000"/>'
            '<circle cx="51" cy="25" r="2" fill="#fff"/>')

def m_table_flags():
    return (flag(26, 10, 30, "#FF9933") + flag(62, 10, 30, "#1F4E79")
            + '<rect x="24" y="38" width="48" height="4" fill="#6E542E"/>'
            + '<circle cx="40" cy="30" r="4" fill="#333"/><circle cx="56" cy="30" r="4" fill="#333"/>')

def m_skyline():
    return (building(16, 22, 14, 20, "#5B6770") + building(34, 14, 14, 28, "#3E5C76")
            + building(52, 24, 14, 18, "#7A7F85") + building(70, 18, 12, 24, "#2E7D32")
            + flag(40, 6, 8, "#C8102E"))

def m_steps_down():
    return ('<rect x="18" y="12" width="14" height="30" fill="#1F7A6B"/>'
            '<rect x="36" y="22" width="14" height="20" fill="#2A9D8F"/>'
            '<rect x="54" y="30" width="14" height="12" fill="#C8102E"/>'
            '<text x="25" y="10" font-family="Arial" font-size="7" fill="#fff">1000</text>'
            '<text x="61" y="28" font-family="Arial" font-size="7" fill="#fff">70</text>')

def m_jets():
    return ('<polygon points="20,22 44,18 44,24 20,28" fill="#5B6770"/>'
            '<polygon points="52,30 76,26 76,32 52,36" fill="#7A7F85"/>'
            '<ellipse cx="30" cy="12" rx="12" ry="4" fill="#fff" opacity="0.8"/>'
            '<ellipse cx="66" cy="16" rx="12" ry="4" fill="#fff" opacity="0.8"/>')

def m_chart_up():
    return (chart(16, 14, 64, 26, [0.1, 0.25, 0.2, 0.5, 0.75, 0.95], "#2E7D32")
            + '<text x="84" y="16" font-family="Arial" font-size="12" font-weight="bold" fill="#2E7D32">$</text>')

def m_coin():
    return ('<circle cx="48" cy="26" r="16" fill="#D9A441"/>'
            '<circle cx="48" cy="26" r="12" fill="none" stroke="#8C6D3F" stroke-width="2"/>'
            '<text x="48" y="31" font-family="Arial" font-size="13" font-weight="bold" fill="#6E542E" text-anchor="middle">B</text>'
            '<polyline points="48,10 44,20 52,16 46,26" fill="none" stroke="#C8102E" stroke-width="2"/>')

def m_barrel():
    return ('<rect x="34" y="14" width="28" height="28" rx="4" fill="#222"/>'
            '<rect x="34" y="22" width="28" height="3" fill="#555"/>'
            '<rect x="34" y="32" width="28" height="3" fill="#555"/>'
            + chart(14, 10, 68, 22, [0.1, 0.3, 0.25, 0.6, 0.9], "#C8102E"))

def m_gold():
    return ('<polygon points="22,34 34,34 32,42 24,42" fill="#D9A441"/>'
            '<polygon points="40,34 52,34 50,42 42,42" fill="#F2C14E"/>'
            '<polygon points="58,34 70,34 68,42 60,42" fill="#D9A441"/>'
            '<polygon points="31,24 43,24 41,32 33,32" fill="#F2C14E"/>'
            '<polygon points="49,24 61,24 59,32 51,32" fill="#D9A441"/>')

def m_bank():
    return (m_court()
            + '<circle cx="48" cy="15" r="5" fill="#F5EFE0" stroke="#333"/>'
            '<line x1="48" y1="15" x2="48" y2="11" stroke="#333" stroke-width="1.5"/>'
            '<line x1="48" y1="15" x2="51" y2="16" stroke="#333" stroke-width="1.5"/>')

def m_queue():
    return (person(26, 22, "#3E5C76") + person(48, 22, "#7A4A2B") + person(70, 22, "#2E7D32")
            + '<rect x="18" y="12" width="60" height="5" rx="2" fill="#C8102E"/>'
            '<text x="48" y="10" font-family="Arial" font-size="7" fill="#C8102E" text-anchor="middle"></text>')

def m_manila():
    return (building(16, 24, 12, 18, "#5B6770") + building(32, 16, 12, 26, "#3E5C76")
            + building(48, 26, 12, 16, "#7A7F85")
            + chart(14, 8, 68, 22, [0.9, 0.7, 0.75, 0.4, 0.2], "#C8102E"))

def m_store():
    return ('<rect x="20" y="20" width="56" height="22" fill="#7A4A2B"/>'
            '<polygon points="16,20 80,20 74,12 22,12" fill="#C8102E"/>'
            '<rect x="30" y="28" width="14" height="14" fill="#F5EFE0"/>'
            '<rect x="52" y="28" width="14" height="14" fill="#F5EFE0"/>'
            + chart(14, 6, 68, 12, [0.9, 0.6, 0.65, 0.3], "#C8102E"))

def m_neuron():
    return ('<circle cx="30" cy="20" r="6" fill="#7B2CBF"/>'
            '<circle cx="58" cy="14" r="5" fill="#9D4EDD"/>'
            '<circle cx="66" cy="32" r="6" fill="#7B2CBF"/>'
            '<circle cx="38" cy="34" r="5" fill="#C77DFF"/>'
            '<line x1="30" y1="20" x2="58" y2="14" stroke="#9D4EDD" stroke-width="2"/>'
            '<line x1="58" y1="14" x2="66" y2="32" stroke="#9D4EDD" stroke-width="2"/>'
            '<line x1="30" y1="20" x2="38" y2="34" stroke="#9D4EDD" stroke-width="2"/>'
            '<line x1="38" y1="34" x2="66" y2="32" stroke="#9D4EDD" stroke-width="2"/>')

def m_tower():
    return ('<polygon points="44,8 52,8 50,42 46,42" fill="#5B6770"/>'
            '<circle cx="48" cy="6" r="4" fill="#C8102E"/>'
            '<path d="M60 14 Q70 24 60 34" fill="none" stroke="#2E7D32" stroke-width="2"/>'
            '<path d="M36 14 Q26 24 36 34" fill="none" stroke="#2E7D32" stroke-width="2"/>'
            '<circle cx="68" cy="24" r="3" fill="#2E7D32"/><circle cx="28" cy="24" r="3" fill="#2E7D32"/>')

def m_taekwondo():
    return ('<circle cx="40" cy="14" r="5" fill="#333"/>'
            '<rect x="36" y="19" width="8" height="14" rx="3" fill="#F5EFE0" stroke="#333"/>'
            '<line x1="40" y1="33" x2="30" y2="42" stroke="#333" stroke-width="3"/>'
            '<line x1="40" y1="33" x2="62" y2="18" stroke="#C8102E" stroke-width="4"/>'
            '<rect x="34" y="26" width="12" height="3" fill="#C8102E"/>'
            '<rect x="66" y="10" width="14" height="20" fill="#1F4E79"/>')

def m_phone():
    return ('<rect x="36" y="8" width="24" height="36" rx="4" fill="#222"/>'
            '<rect x="39" y="12" width="18" height="28" fill="#7B2CBF"/>'
            '<polyline points="41,30 46,22 50,27 55,18" fill="none" stroke="#fff" stroke-width="2"/>'
            '<path d="M62 18 Q70 24 62 30" fill="none" stroke="#F2C14E" stroke-width="2"/>'
            '<path d="M30 18 Q22 24 30 30" fill="none" stroke="#F2C14E" stroke-width="2"/>')

def m_opera():
    return ('<rect x="14" y="8" width="12" height="34" fill="#7A1F2B"/>'
            '<rect x="70" y="8" width="12" height="34" fill="#7A1F2B"/>'
            '<rect x="26" y="8" width="44" height="34" fill="#D9A441"/>'
            '<circle cx="40" cy="24" r="7" fill="#F5EFE0"/>'
            '<circle cx="56" cy="24" r="7" fill="#F5EFE0"/>'
            '<circle cx="38" cy="22" r="1.6" fill="#222"/><circle cx="54" cy="22" r="1.6" fill="#222"/>'
            '<path d="M36 28 Q40 31 44 28" fill="none" stroke="#222" stroke-width="1.5"/>'
            '<path d="M52 28 Q56 31 60 28" fill="none" stroke="#222" stroke-width="1.5"/>')

def m_euro_mic():
    return ('<rect x="44" y="12" width="8" height="18" rx="4" fill="#333"/>'
            '<rect x="47" y="30" width="2" height="10" fill="#333"/>'
            '<circle cx="48" cy="10" r="9" fill="none" stroke="#F2C14E" stroke-width="2"/>'
            '<circle cx="24" cy="16" r="2.5" fill="#F2C14E"/><circle cx="72" cy="16" r="2.5" fill="#F2C14E"/>'
            '<circle cx="20" cy="30" r="2.5" fill="#F2C14E"/><circle cx="76" cy="30" r="2.5" fill="#F2C14E"/>')

def m_art():
    return ('<rect x="26" y="10" width="44" height="30" fill="#8C6D3F"/>'
            '<rect x="30" y="14" width="36" height="22" fill="#E8DCC0"/>'
            '<path d="M32 34 L44 22 L52 30 L58 24 L64 32 L64 34 Z" fill="#2E7D32"/>'
            '<circle cx="58" cy="19" r="3" fill="#D9A441"/>'
            '<rect x="18" y="38" width="60" height="4" fill="#5A4632"/>')

def m_chess():
    return ('<rect x="24" y="10" width="48" height="32" fill="#F5EFE0" stroke="#333"/>'
            '<rect x="24" y="10" width="12" height="8" fill="#222"/>'
            '<rect x="48" y="10" width="12" height="8" fill="#222"/>'
            '<rect x="36" y="18" width="12" height="8" fill="#222"/>'
            '<rect x="60" y="18" width="12" height="8" fill="#222"/>'
            '<rect x="24" y="26" width="12" height="8" fill="#222"/>'
            '<rect x="48" y="26" width="12" height="8" fill="#222"/>'
            '<rect x="36" y="34" width="12" height="8" fill="#222"/>'
            '<rect x="60" y="34" width="12" height="8" fill="#222"/>'
            '<circle cx="42" cy="24" r="5" fill="#C8102E"/>')

def m_storm():
    return ('<ellipse cx="48" cy="16" rx="26" ry="10" fill="#5B6770"/>'
            '<ellipse cx="30" cy="20" rx="14" ry="7" fill="#7A7F85"/>'
            '<line x1="30" y1="30" x2="26" y2="40" stroke="#1F7A6B" stroke-width="2"/>'
            '<line x1="48" y1="30" x2="44" y2="40" stroke="#1F7A6B" stroke-width="2"/>'
            '<line x1="66" y1="30" x2="62" y2="40" stroke="#1F7A6B" stroke-width="2"/>'
            '<rect x="24" y="36" width="34" height="8" rx="3" fill="#C8102E"/>'
            '<circle cx="32" cy="45" r="3" fill="#222"/><circle cx="50" cy="45" r="3" fill="#222"/>')

def m_quake():
    return ('<polyline points="10,26 24,26 30,12 38,38 46,18 54,32 62,26 86,26" fill="none" stroke="#C8102E" stroke-width="3"/>'
            '<polyline points="20,42 34,50 48,42 62,52 76,42" fill="none" stroke="#3A3A3A" stroke-width="2"/>')

def m_strike():
    return (m_court()
            + '<rect x="70" y="6" width="14" height="9" fill="#F5EFE0" stroke="#333"/>'
            '<text x="77" y="13" font-family="Arial" font-size="6" fill="#C8102E" text-anchor="middle">SHUT</text>')

def m_plane():
    return ('<polygon points="14,28 60,20 78,24 60,28 60,34 40,32 30,38 24,36 28,30" fill="#5B6770"/>'
            '<rect x="20" y="40" width="56" height="2" fill="#3A3A3A"/>'
            + flag(66, 8, 12, "#1F4E79"))

def m_medal():
    return ('<polygon points="40,10 56,10 52,24 44,24" fill="#C8102E"/>'
            '<circle cx="48" cy="32" r="11" fill="#D9A441" stroke="#8C6D3F" stroke-width="2"/>'
            '<text x="48" y="36" font-family="Arial" font-size="10" font-weight="bold" fill="#6E542E" text-anchor="middle">V</text>')

def m_shield():
    return ('<path d="M48 8 L72 16 L72 30 Q72 42 48 50 Q24 42 24 30 L24 16 Z" fill="#1F4E79"/>'
            '<path d="M48 16 L62 21 L62 30 Q62 38 48 43 Q34 38 34 30 L34 21 Z" fill="#F5EFE0"/>'
            '<circle cx="48" cy="29" r="5" fill="#C8102E"/>')

def m_videocall():
    return ('<rect x="12" y="12" width="30" height="22" rx="3" fill="#1F4E79"/>'
            '<rect x="54" y="12" width="30" height="22" rx="3" fill="#C8102E"/>'
            '<circle cx="27" cy="21" r="5" fill="#F5EFE0"/><circle cx="69" cy="21" r="5" fill="#F5EFE0"/>'
            '<line x1="42" y1="23" x2="54" y2="23" stroke="#333" stroke-width="2"/>'
            + chart(14, 36, 68, 6, [0.2, 0.5, 0.4, 0.8], "#D9A441"))

def m_satellite():
    return ('<rect x="40" y="20" width="16" height="12" fill="#9AA0A6"/>'
            '<rect x="20" y="22" width="18" height="8" fill="#1F4E79"/>'
            '<rect x="58" y="22" width="18" height="8" fill="#1F4E79"/>'
            '<circle cx="48" cy="14" r="3" fill="#D9A441"/>'
            '<ellipse cx="48" cy="26" rx="40" ry="14" fill="none" stroke="#F5EFE0" stroke-width="1.5" stroke-dasharray="4 3"/>')

def m_street():
    return (building(14, 18, 16, 24, "#5B6770") + building(66, 20, 16, 22, "#7A7F85")
            + person(38, 24, "#333") + person(50, 24, "#C8102E") + person(60, 24, "#3E5C76")
            + '<ellipse cx="48" cy="12" rx="16" ry="5" fill="#9AA0A6" opacity="0.7"/>')

def m_unhouse():
    return (building(24, 14, 48, 28, "#5B7FA6")
            + '<rect x="44" y="20" width="8" height="8" fill="#F5EFE0"/>'
            + flag(48, 4, 10, "#4A90D9")
            + '<circle cx="48" cy="24" r="3" fill="#1F4E79"/>')

def m_rocket():
    return ('<polygon points="48,6 56,22 54,38 42,38 40,22" fill="#F5EFE0"/>'
            '<polygon points="40,22 32,32 40,30" fill="#C8102E"/>'
            '<polygon points="56,22 64,32 56,30" fill="#C8102E"/>'
            '<circle cx="48" cy="18" r="4" fill="#1F7A6B"/>'
            '<polygon points="44,38 52,38 50,46 46,46" fill="#E8590C"/>'
            '<ellipse cx="48" cy="52" rx="14" ry="3" fill="#E8590C" opacity="0.5"/>')

# (story_no, sky, ground, motif_fn)
SPECS = [
    (3,  "#3E5C76", "#5A4632", m_parliament),   # Germany summons ambassador
    (6,  "#12263F", "#0B1B2E", m_satellite),    # Rassvet
    (10, "#8C6D3F", "#5A4632", m_street),       # Beirut clashes
    (11, "#7FA6C9", "#5B7FA6", m_unhouse),      # UN house Nyala
    (14, "#3E5C76", "#5A4632", m_parliament),   # Eisenkot / Knesset
    (15, "#1F4E79", "#5A4632", m_umbrella),     # Denmark-France nuclear
    (16, "#5B7FA6", "#5A4632", m_flags2),       # OSCE Lugano
    (17, "#5A4632", "#3A2E22", m_refinery),     # Serbia NIS
    (18, "#2E7D32", "#5A4632", m_summit),       # Mercosur
    (19, "#3E5C76", "#5A4632", m_vote),         # India delimitation
    (20, "#5B6770", "#3A3A3A", m_pentagon),     # Hegseth successors
    (21, "#8C6D3F", "#5A4632", m_gate),         # Fort Hood
    (22, "#3E5C76", "#5A4632", m_court),        # SCOTUS AR-15
    (23, "#5B7FA6", "#5A4632", m_mic),          # Ressa ICC
    (24, "#12263F", "#0B1B2E", m_eye),          # EU intel cell
    (25, "#2E7D32", "#5A4632", m_table_flags),  # India-US trade
    (26, "#1F7A6B", "#5A4632", m_skyline),      # Singapore PM Vietnam
    (27, "#3E5C76", "#5A4632", m_steps_down),   # Danantara 1000->70
    (28, "#7FA6C9", "#5B7FA6", m_jets),         # Japan-China patrols
    (29, "#2E7D32", "#1F4E29", m_chart_up),     # Dollar 21-mo high
    (30, "#B71C1C", "#3A3A3A", m_coin),         # Bitcoin <60k
    (31, "#5A4632", "#3A2E22", m_barrel),       # Oil up
    (32, "#8C6D3F", "#5A4632", m_gold),         # Gold $3,692
    (33, "#3E5C76", "#5A4632", m_bank),         # RBI decision Friday
    (34, "#8C6D3F", "#5A4632", m_queue),        # Argentina poverty 43.4%
    (35, "#1F7A6B", "#5A4632", m_manila),       # Philippines growth cut
    (36, "#7A1F2B", "#3A3A3A", m_store),        # Salesforce & Macy's slide
    (38, "#7B2CBF", "#3A2E5A", m_neuron),       # KAIST Alzheimer
    (41, "#2E7D32", "#1F4E29", m_tower),        # Vodafone Africa EUR433M
    (42, "#1F4E79", "#5A4632", m_taekwondo),    # UNESCO taekwondo
    (43, "#7B2CBF", "#222222", m_phone),        # Spotify Wrapped
    (44, "#7A1F2B", "#5A4632", m_opera),        # La Scala drops blackface
    (45, "#1F4E79", "#5A4632", m_euro_mic),     # Kamille Eurovision
    (46, "#8C6D3F", "#5A4632", m_art),          # Ibrahim Mahama art list
    (47, "#3E5C76", "#5A4632", m_chess),        # Gukesh-Sindarov G8
    (49, "#5B6770", "#3A3A3A", m_storm),        # SoCal storm floods
    (50, "#C8102E", "#3A3A3A", m_quake),        # Mackay quake M5.3
    (51, "#3E5C76", "#5A4632", m_strike),       # India bank strike
    (52, "#5B7FA6", "#5A4632", m_plane),        # Assad aide to France
    (53, "#8C6D3F", "#5A4632", m_medal),        # VC David Hore
    (54, "#12263F", "#0B1B2E", m_shield),       # ASIO warns
    (55, "#1F4E79", "#5A4632", m_videocall),    # Japan-US yen talks
]

for n, sky, ground, fn in SPECS:
    svg = thumb(n, sky, ground, fn())
    p = os.path.join(OUT, f"t{n:02d}.svg")
    with open(p, "w") as f:
        f.write(svg)
    print(n, p, len(svg), "B")

# ---------- world map ----------
# equirectangular, viewBox 0 0 720 320; land = rough continent polygons
LAND = "#7A9B6D"
CONTINENTS = [
    # North America
    "40,60 90,45 130,40 170,45 200,60 210,80 190,105 160,110 140,130 110,125 80,110 50,95 30,80",
    # Greenland
    "215,28 250,22 265,35 240,48 220,42",
    # South America
    "165,150 195,145 220,160 235,190 225,230 205,260 190,235 170,190",
    # Africa
    "330,120 375,110 420,120 445,150 430,190 400,230 375,235 350,200 330,160",
    # Europe
    "350,55 390,45 430,50 440,70 410,85 380,80 355,70",
    # Asia
    "440,50 520,35 620,40 690,60 680,95 640,120 580,135 520,120 470,105 440,80",
    # SE Asia islands / Indonesia
    "560,150 600,145 640,155 660,170 620,175 580,168",
    # Australia
    "600,210 660,205 690,225 670,255 620,250 595,230",
]
PINS = [  # (story, lat, lon, label)
    (1, 50.45, 30.52, "KYIV"), (2, 46.48, 30.72, "ODESA"),
    (4, 24.71, 46.68, "RIYADH"), (5, 26.5, 56.0, "HORMUZ"),
    (7, 31.5, 34.47, "GAZA"), (8, 11.0, 34.0, "BLUE NILE"),
    (9, 21.0, 96.0, "MYANMAR"), (12, -2.53, 140.72, "JAYAPURA"),
    (13, 39.9, 116.4, "BEIJING"), (37, 0.0, -140.0, "EL NINO"),
    (39, 38.9, -77.04, "WASHINGTON"), (40, 28.39, -80.61, "CLIPPER"),
    (48, 0.0, 101.0, "SUMATRA"),
]
W, H = 720, 320
# Builder fix 2026-12-03: display is a 350x96 strip (aspect 4.86); a full-height
# viewBox gets centre-cropped by object-fit:cover and hides pins 1, 2, 13, 39.
# Crop the viewBox to the pin band y=20..210 so all 13 pins stay visible.
VIEWBOX = "0 20 720 190"
def xy(lat, lon):
    return ((lon + 180) / 360 * W, (90 - lat) / 180 * H)
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VIEWBOX}" width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="#BFD9DE"/>']
# graticule
for gx in range(0, 721, 60):
    parts.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="#fff" stroke-width="1" opacity="0.35"/>')
for gy in range(0, 321, 40):
    parts.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#fff" stroke-width="1" opacity="0.35"/>')
for poly in CONTINENTS:
    parts.append(f'<polygon points="{poly}" fill="{LAND}" stroke="#5C7A52" stroke-width="1.5"/>')
# pin nudges to avoid overlap in the Kyiv/Odesa/Gaza cluster and DC/Canaveral
NUDGE = {1: (-12, -14), 2: (14, 12), 5: (10, -8), 7: (-16, 8), 39: (-8, -10), 40: (10, 10)}
for n, lat, lon, label in PINS:
    x, y = xy(lat, lon)
    dx, dy = NUDGE.get(n, (0, 0))
    x, y = x + dx, y + dy
    parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{RED}" stroke="#fff" stroke-width="2"/>')
    parts.append(f'<text x="{x:.0f}" y="{y+4:.0f}" font-family="Arial,Helvetica,sans-serif" font-size="12" font-weight="bold" fill="#fff" text-anchor="middle">{n}</text>')
parts.append('</svg>')
mp = os.path.join(SVGDIR, "world-map.svg")
with open(mp, "w") as f:
    f.write("".join(parts))
print("map", mp, len("".join(parts)), "B")
print("pins:", [(n, [round(v) for v in xy(la, lo)]) for n, la, lo, _ in PINS])
