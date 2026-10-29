"""Ubah LaTeX sederhana menjadi persamaan Word (OMML) agar rumus tampil sebagai persamaan asli, bukan teks biasa.

Yang didukung: huruf dan angka, operator (+ - = ( ) %), \\times, \\frac{a}{b}, subskrip X_{ab} atau X_a, \\text{kata}.
Huruf tunggal dicetak miring (kaidah penulisan variabel); angka, operator, dan \\text{...} tegak.
"""
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SIMBOL = {'\\times': '×', '\\cdot': '·', '\\%': '%', '-': '−'}


def _run(teks, tegak=False):
    r = OxmlElement('m:r')
    if tegak:
        rp = OxmlElement('m:rPr'); sty = OxmlElement('m:sty'); sty.set(qn('m:val'), 'p'); rp.append(sty); r.append(rp)
    wr = OxmlElement('w:rPr'); f = OxmlElement('w:rFonts')
    f.set(qn('w:ascii'), 'Cambria Math'); f.set(qn('w:hAnsi'), 'Cambria Math'); wr.append(f); r.append(wr)
    t = OxmlElement('m:t'); t.text = teks
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    r.append(t)
    return r


def _wadah(nama, isi):
    e = OxmlElement(nama)
    for x in isi:
        e.append(x)
    return e


def _grup(s, i):
    """Baca {...} mulai s[i] == '{'; kembalikan (teks dalam, indeks sesudah '}')."""
    tingkat, j = 0, i
    while True:
        if s[j] == '{':
            tingkat += 1
        elif s[j] == '}':
            tingkat -= 1
            if tingkat == 0:
                return s[i + 1:j], j + 1
        j += 1


def _urai(s):
    hasil, i = [], 0
    while i < len(s):
        c = s[i]
        if c == ' ':
            i += 1
            continue
        if s.startswith('\\frac', i):
            a, i = _grup(s, i + 5)
            b, i = _grup(s, i)
            hasil.append(_wadah('m:f', [_wadah('m:num', _urai(a)), _wadah('m:den', _urai(b))]))
            continue
        if s.startswith('\\text', i):
            a, i = _grup(s, i + 5)
            hasil.append(_run(a, tegak=True))
            continue
        cocok = next((k for k in SIMBOL if s.startswith(k, i)), None)
        if cocok:
            hasil.append(_run(SIMBOL[cocok], tegak=True))
            i += len(cocok)
            continue
        if c == '_' and hasil:
            if s[i + 1] == '{':
                a, i = _grup(s, i + 1)
            else:
                a, i = s[i + 1], i + 2
            dasar = hasil.pop()
            hasil.append(_wadah('m:sSub', [_wadah('m:e', [dasar]), _wadah('m:sub', _urai(a))]))
            continue
        hasil.append(_run(c, tegak=not c.isalpha()))
        i += 1
    return hasil


def omath(latex):
    """Elemen m:oMath untuk satu rumus."""
    return _wadah('m:oMath', _urai(latex))


def omath_para(latex):
    """Persamaan tampilan (m:oMathPara) rata kiri, agar pecahan tidak diperkecil seperti rumus sebaris."""
    pr = OxmlElement('m:oMathParaPr')
    jc = OxmlElement('m:jc'); jc.set(qn('m:val'), 'left'); pr.append(jc)
    return _wadah('m:oMathPara', [pr, omath(latex)])
