# Hoofdstukiconen voor de jaarcursussen in Word: zelfde lijnstijl als de iconen van de startpagina (viewBox 0 0 48 48).
# Bestaande iconen komen uit index.html; NIEUW zijn extra iconen zodat elk hoofdstuk binnen een cursus een eigen icoon heeft.
P = 'marker-end="url(#PIJL)"'
F = 'fill="currentColor" fill-opacity=".15"'
NIEUW = {
 'lamp': f'<path d="M24 9a10 10 0 0 1 6 18v4h-12v-4a10 10 0 0 1 6-18z" {F}/><path d="M19 35h10M20 39h8"/><path d="M24 2v3M9 9l2 2M39 9l-2 2M5 21h3M43 21h-3"/>',
 'spiegel': f'<rect x="30" y="4" width="9" height="40" rx="2" {F}/><path d="M33 9l3-3M33 15l3-3" stroke-width="1.2"/><path d="M30 24H12" stroke-dasharray="2.5 2.5" stroke-width="1.2"/><path d="M6 10l23 13" {P}/><path d="M29 25l-23 13" {P}/>',
 'lens': f'<path d="M24 8q7 16 0 32q-7-16 0-32z" {F}/><path d="M4 15h19l18 9M4 24h37M4 33h19l18-9" stroke-width="1.4"/><circle cx="41" cy="24" r="1.8" fill="currentColor"/>',
 'aarde': f'<circle cx="24" cy="24" r="11" {F}/><path d="M17 19q5 2 3 6q-3 3 1 6M28 15q-2 4 2 6q4 1 3 6"/><path d="M24 2v8M44 24h-8M9 39l6-6" {P}/>',
 'wrijving': f'<path d="M4 20h40v6l-4 4l-4-4l-4 4l-4-4l-4 4l-4-4l-4 4l-4-4l-4 4l-4-4z" {F}/><path d="M4 42h40v-8l-4-4l-4 4l-4-4l-4 4l-4-4l-4 4l-4-4l-4 4l-4-4l-4 4z"/><path d="M14 12h20" {P}/><path d="M34 48h-0"/>',
 'veer': f'<path d="M10 5h28"/><path d="M24 5v4l-7 2l14 4l-14 4l14 4l-14 4l7 2v3"/><rect x="16" y="32" width="16" height="11" rx="2" {F}/>',
 'wip': f'<path d="M24 30l-7 11h14z" {F}/><path d="M5 22l38 12" stroke-width="2.4"/><rect x="7" y="13" width="7" height="7" rx="1.5" transform="rotate(17 10 17)" {F}/><circle cx="38" cy="26" r="4" {F}/>',
 'as': f'<path d="M4 32h40" {P}/><path d="M10 29v6M18 29v6M26 29v6M34 29v6" stroke-width="1.2"/><circle cx="10" cy="32" r="2.5" fill="currentColor"/><circle cx="34" cy="32" r="2.5" fill="currentColor"/><path d="M10 20h23" {P}/><text x="22" y="16" font-size="8" fill="currentColor" stroke="none" text-anchor="middle" font-style="italic" font-family="Calibri,Arial">Δx</text>',
 'punaise': f'<ellipse cx="24" cy="10" rx="11" ry="4" {F}/><path d="M17 12l3 12h8l3-12"/><path d="M24 24v10"/><path d="M4 34h40"/><path d="M4 38h40" stroke-width="1.1" stroke-dasharray="3 2"/><path d="M24 3v-1" stroke-width="0"/>',
 'ballon': f'<path d="M24 4c9 0 14 7 14 14c0 9-8 16-14 18c-6-2-14-9-14-18c0-7 5-14 14-14z" {F}/><path d="M22 36h4l-2 3z" fill="currentColor"/><path d="M24 39q-3 4 1 6"/>'
           '<circle cx="19" cy="15" r="1.6" fill="currentColor"/><circle cx="28" cy="13" r="1.6" fill="currentColor"/><circle cx="24" cy="22" r="1.6" fill="currentColor"/><circle cx="31" cy="24" r="1.6" fill="currentColor"/><circle cx="17" cy="25" r="1.6" fill="currentColor"/>',
 'boot': f'<path d="M6 22h36l-6 12h-24z" {F}/><path d="M24 22V8l10 9h-10"/><path d="M2 30q4-3 8 0t8 0t8 0t8 0t8 0t8 0" stroke-width="1.3"/><path d="M24 44v-8" {P}/>',
 'arbeid': f'<rect x="8" y="16" width="14" height="14" rx="1.5" {F}/><path d="M4 30h40"/><path d="M22 23h12" {P}/><path d="M8 37h30" stroke-dasharray="2.5 2" stroke-width="1.2" {P}/>',
 'rendement': f'<path d="M3 12h22q9 0 9 9v0h-6q0-3-3-3H3z" {F}/><path d="M3 12h36v6H3"/><path d="M39 9l6 6l-6 6z" fill="currentColor"/><path d="M28 21v14h6V21"/><path d="M25 35h12l-6 7z" fill="currentColor"/><text x="40" y="40" font-size="7" fill="currentColor" stroke="none" font-family="Calibri,Arial">Q</text>',
 'ijsblok': f'<path d="M8 18l12-6l14 5l-12 6z" {F}/><path d="M8 18v14l14 6v-15M34 17v14l-12 7"/><path d="M40 28c0 0 4 5 4 8a4 4 0 0 1-8 0c0-3 4-8 4-8z" {F}/>',
 'zuiger': f'<rect x="8" y="16" width="26" height="16" rx="2"/><rect x="28" y="16" width="4" height="16" {F}/><path d="M32 24h12M44 18v12M8 24H3"/><circle cx="13" cy="21" r="1.6" fill="currentColor"/><circle cx="20" cy="27" r="1.6" fill="currentColor"/><circle cx="24" cy="20" r="1.6" fill="currentColor"/><circle cx="15" cy="28" r="1.6" fill="currentColor"/>',
 'batterij': f'<rect x="16" y="11" width="16" height="32" rx="3" {F}/><rect x="20" y="6" width="8" height="5" rx="1"/><path d="M21 18h6M24 15v6M21 36h6"/>',
 'meter': f'<rect x="10" y="4" width="28" height="38" rx="4" {F}/><rect x="15" y="9" width="18" height="10" rx="1.5"/><text x="24" y="17" font-size="7" fill="currentColor" stroke="none" text-anchor="middle" font-family="Calibri,Arial" font-weight="700">2,5 A</text><circle cx="24" cy="29" r="6"/><path d="M24 29l3-4"/><circle cx="17" cy="38" r="1.3" fill="currentColor"/><circle cx="31" cy="38" r="1.3" fill="currentColor"/>',
 'veldlijnen': f'<circle cx="24" cy="24" r="6" {F}/><path d="M21 24h6M24 21v6"/>' + ''.join(f'<path d="M{24 + 9 * c:.1f} {24 + 9 * s:.1f}L{24 + 20 * c:.1f} {24 + 20 * s:.1f}" {P}/>' for c, s in [(1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)]),
 'motor': f'<rect x="3" y="14" width="9" height="20" rx="1.5" {F}/><rect x="36" y="14" width="9" height="20" rx="1.5" {F}/><text x="7.5" y="27" font-size="8" fill="currentColor" stroke="none" text-anchor="middle" font-family="Calibri,Arial" font-weight="700">N</text><text x="40.5" y="27" font-size="8" fill="currentColor" stroke="none" text-anchor="middle" font-family="Calibri,Arial" font-weight="700">Z</text>'
          f'<rect x="17" y="17" width="14" height="14"/><path d="M15 10a12 12 0 0 1 18 0" {P}/><path d="M24 31v10"/>',
 'spoel': '<path d="M20 12v24M24 12v24M28 12v24M32 12v24M36 12v24" stroke-width="1.3"/><path d="M20 12q2-3 4 0q2-3 4 0q2-3 4 0q2-3 4 0M20 36q2 3 4 0q2 3 4 0q2 3 4 0q2 3 4 0"/>'
          f'<rect x="2" y="20" width="12" height="8" rx="1" {F}/><path d="M7 16h8" {P}/><path d="M36 36v6h-16v-6"/>',
 'straling': f'<circle cx="24" cy="24" r="3.5" fill="currentColor"/>' + ''.join(f'<path d="M24 24l{a}" {F} stroke-width="1.6" transform="rotate({r} 24 24)" d2=""/>' for a, r in []) +
             ''.join(f'<path d="M30 24A6 6 0 0 0 27 18.8L33 8.4A18 18 0 0 1 42 24z" transform="rotate({r} 24 24)" fill="currentColor" fill-opacity=".35"/>' for r in (0, 120, 240)) + '<circle cx="24" cy="24" r="20"/>',
 'centrale': f'<path d="M10 42q4-12 0-24h16q-4 12 0 24z" {F}/><path d="M30 42v-14h10v14M4 42h40"/><path d="M14 14q-2-5 3-6q1-5 6-3q4-2 5 3"/>',
 'receptor': f'<path d="M5 14q4 10 0 20M10 12q5 12 0 24M15 10q6 14 0 28" stroke-width="1.4"/><path d="M26 10q14-2 16 14q-2 16-16 14q-6-14 0-28z" {F}/><circle cx="34" cy="24" r="3" fill="currentColor"/>',
 'zonplant': f'<circle cx="38" cy="10" r="5" {F}/><path d="M38 1v2M47 10h-2M44 4l-1.5 1.5M44 16l-1.5-1.5"/><path d="M14 36h16l-2 8h-12z" {F}/><path d="M22 36q-1-12 10-20"/><path d="M23 28q-8-2-10-8q8 0 10 8zM26 22q2-8 9-9q-2 7-9 9z" {F}/>',
 'slak': f'<path d="M20 38c-8 0-12-6-12-12c0-8 7-13 14-13c8 0 12 6 12 12c0 6-5 10-10 10c-5 0-8-4-8-8c0-4 3-6 6-6c3 0 5 2 5 4" {F}/><path d="M4 40h30c6 0 8-4 8-8v-6"/><path d="M40 26l-3-8M44 26l2-8"/><circle cx="37" cy="17" r="1.5" fill="currentColor"/><circle cx="46" cy="17" r="1.5" fill="currentColor"/>',
 'lichaam': f'<circle cx="24" cy="7" r="4.5" {F}/><path d="M24 12c-6 0-9 2-10 8l-2 10M24 12c6 0 9 2 10 8l2 10M17 20v10c0 4 1 6 2 13M31 20v10c0 4-1 6-2 13M24 30v13"/>'
            '<path d="M24 12v16" stroke-dasharray="2 2" stroke-width="1.2"/><circle cx="26" cy="20" r="2" fill="currentColor"/>',
 'hersenen': f'<path d="M10 26c-5-2-5-10 0-12c0-6 7-9 11-6c3-4 11-3 13 1c6 0 9 6 6 10c3 4 0 10-5 10c-2 4-8 4-11 1c-4 2-10 1-11-3c-3 0-4-1-3-1z" {F}/>'
             '<path d="M16 14q4 3 2 7M26 10q-2 5 2 8M33 16q-4 2-2 7M20 26q4-2 8 1" stroke-width="1.2"/><path d="M28 30q0 6 2 12"/>',
 'reflex': f'<rect x="34" y="4" width="8" height="8" rx="2" {F}/><rect x="34" y="14" width="8" height="8" rx="2" {F}/><rect x="34" y="24" width="8" height="8" rx="2" {F}/><rect x="34" y="34" width="8" height="8" rx="2" {F}/>'
           f'<path d="M6 36q0-18 26-18" {P}/><path d="M32 30q-18 2-22 10" {P}/><path d="M3 40q3-6 6-2q2 3 5 1" stroke-width="1.3"/>',
 'hormoon': f'<path d="M14 6c6-2 14-2 20 0c2 6-2 12-10 12c-8 0-12-6-10-12z" {F}/><path d="M24 20c0 0 3 4 3 6a3 3 0 0 1-6 0c0-2 3-6 3-6z" fill="currentColor"/>'
            '<path d="M2 34q11-4 22 0t22 0M2 44q11-4 22 0t22 0"/><circle cx="12" cy="39" r="1.6" fill="currentColor"/><circle cx="30" cy="40" r="1.6" fill="currentColor"/><path d="M38 39h6" stroke-width="1.2"/>',
 'formulechem': '<text x="24" y="30" font-size="16" fill="currentColor" stroke="none" text-anchor="middle" font-family="Calibri,Arial" font-weight="700">3 H<tspan font-size="10" dy="4">2</tspan><tspan dy="-4">O</tspan></text><path d="M6 38h36" stroke-width="1.2"/><path d="M6 12h36" stroke-width="1.2"/>',
 'balans': f'<path d="M24 8v32M14 42h20M8 14h32"/><path d="M8 14l-5 12h10zM40 14l-5 12h10z" {F}/><circle cx="24" cy="8" r="2" fill="currentColor"/>',
 'vlam': f'<path d="M24 4c4 8 12 12 12 24a12 12 0 0 1-24 0c0-6 3-9 5-12c1 4 3 5 4 5c-1-6 1-12 3-17z" {F}/><path d="M24 26c2 3 5 5 5 9a5 5 0 0 1-10 0c0-3 3-5 5-9z" fill="currentColor" fill-opacity=".4"/>',
 'ionnieuw': f'<circle cx="18" cy="28" r="13" {F}/><path d="M12 28h12M18 22v12" stroke-width="2.4"/><path d="M31 18l9-9" {P}/><circle cx="42" cy="7" r="2.2" fill="currentColor"/><text x="36" y="24" font-size="7.5" fill="currentColor" stroke="none" font-family="Calibri,Arial" font-style="italic">e⁻</text>',
}

# Per cursus: hoofdstuk (thema, nummer) -> icoon. Binnen één cursus komt elk icoon maar één keer voor.
HFD = {
 'fysica-3nw': {'1_1': 'lamp', '1_2': 'spiegel', '1_3': 'optica', '1_4': 'lens', '2_1': 'rekenen', '2_2': 'krachten', '2_3': 'beweging', '2_4': 'aarde', '2_5': 'wrijving', '2_6': 'veer', '2_7': 'wip', '4_1': 'as', '4_2': 'grafiek'},
 'fysica-4nw': {'1_1': 'punaise', '1_2': 'ballon', '1_3': 'druk', '1_4': 'boot', '2_1': 'energie', '2_2': 'arbeid', '2_3': 'rendement', '3_1': 'warmte', '3_2': 'ijsblok', '3_3': 'zuiger', '4_1': 'ladingen', '4_2': 'batterij', '4_3': 'meter', '4_4': 'schakeling'},
 'fysica-5wet': {'1_1': 'elektroscoop', '1_2': 'ladingen', '1_3': 'veldlijnen', '1_4': 'potentiaal', '2_3': 'schakeling', '3_1': 'magneet', '3_2': 'motor', '3_3': 'spoel', '4_1': 'atoom', '4_2': 'straling', '4_3': 'centrale'},
 'fysica-3aso': {'1_1': 'rekenen', '1_2': 'krachten', '1_3': 'beweging', '1_4': 'aarde', '1_5': 'veer', '2_1': 'as', '2_2': 'grafiek'},
 'biologie-3aso': {'1_1': 'blad', '1_2': 'feedback', '2_1': 'receptor', '2_2': 'oog', '2_3': 'lens', '2_4': 'zonplant', '3_1': 'effector', '3_2': 'spier', '3_3': 'klier', '3_4': 'slak', '4_1': 'lichaam', '4_2': 'hersenen', '4_3': 'neuron', '4_4': 'reflex', '4_5': 'hormoon'},
 'chemie-3aso': {'1_1': 'ruit', '1_2': 'mengsel', '1_3': 'trechter', '2_1': 'modellen', '2_2': 'atoom', '2_3': 'pse', '2_4': 'ionnieuw', '3_1': 'formulechem', '3_2': 'binding', '4_1': 'balans', '4_2': 'vlam'},
}
