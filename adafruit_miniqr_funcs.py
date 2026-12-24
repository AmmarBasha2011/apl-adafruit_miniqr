"""مولّد تلقائياً — مكتبة adafruit_miniqr لـ APL.

مكتبة adafruit_miniqr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adafruit_miniqr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAFRUIT_MINIQR_FUNCS = {
    "مكتبة_QR_بيت_بوفير": "adafruit_miniqr.QRBitBuffer",
    "مكتبة_QR_بيت_بوفير_بوت": "adafruit_miniqr.QRBitBuffer.put",
    "مكتبة_QR_بيت_بوفير_بوت_بيت": "adafruit_miniqr.QRBitBuffer.put_bit",
    "مكتبة_QR_بيت_بوفير_جلب": "adafruit_miniqr.QRBitBuffer.get",
    "مكتبة_QR_بيت_بوفير_جلب_طول_بيتس": "adafruit_miniqr.QRBitBuffer.get_length_bits",
    "مكتبة_QR_بيت_ماتريكس": "adafruit_miniqr.QRBitMatrix",
    "مكتبة_QR_كثير_حدود": "adafruit_miniqr.QRPolynomial",
    "مكتبة_QR_كثير_حدود_جلب": "adafruit_miniqr.QRPolynomial.get",
    "مكتبة_QR_كثير_حدود_جلب_طول": "adafruit_miniqr.QRPolynomial.get_length",
    "مكتبة_QR_كثير_حدود_مولتيبلي": "adafruit_miniqr.QRPolynomial.multiply",
    "مكتبة_QR_كود": "adafruit_miniqr.QRCode",
    "مكتبة_QR_كود_أضف_بيانات": "adafruit_miniqr.QRCode.add_data",
    "مكتبة_QR_كود_ماك": "adafruit_miniqr.QRCode.make",
    "مكتبة_QR_وتيل": "adafruit_miniqr.QRUtil",
    "مكتبة_QR_وتيل_جلب_BCH_ديجيت": "adafruit_miniqr.QRUtil.get_BCH_digit",
    "مكتبة_QR_وتيل_جلب_BCH_نوع_رقم": "adafruit_miniqr.QRUtil.get_BCH_type_number",
    "مكتبة_QR_وتيل_جلب_BCH_نوع_معلومات": "adafruit_miniqr.QRUtil.get_BCH_type_info",
    "مكتبة_QR_وتيل_جلب_باتيرن_بوسيتيون": "adafruit_miniqr.QRUtil.get_pattern_position",
    "مكتبة_QR_وتيل_جلب_خطأ_كوريكت_كثير_حدود": "adafruit_miniqr.QRUtil.get_error_correct_polynomial",
    "مكتبة_QR_وتيل_جلب_ماسك": "adafruit_miniqr.QRUtil.get_mask",
}

ADAFRUIT_MINIQR_CONSTS = {
    "مكتبة_EXP_TABLE": "adafruit_miniqr.EXP_TABLE",
    "مكتبة_H": "adafruit_miniqr.H",
    "مكتبة_L": "adafruit_miniqr.L",
    "مكتبة_LOG_TABLE": "adafruit_miniqr.LOG_TABLE",
    "مكتبة_M": "adafruit_miniqr.M",
    "مكتبة_Q": "adafruit_miniqr.Q",
    "مكتبة_QR_وتيل_G15": "adafruit_miniqr.QRUtil.G15",
    "مكتبة_QR_وتيل_G15_MASK": "adafruit_miniqr.QRUtil.G15_MASK",
    "مكتبة_QR_وتيل_G18": "adafruit_miniqr.QRUtil.G18",
}

IMPORT_MODULES = ['adafruit_miniqr']
IMPORT_CHECK = r"(?<![\w.])(?:adafruit_miniqr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAFRUIT_MINIQR_HELP = [
    "# adafruit_miniqr - مكتبة adafruit_miniqr للغة APL",
]

_ADAFRUIT_MINIQR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adafruit_miniqr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAFRUIT_MINIQR_CONSTS:
        return ADAFRUIT_MINIQR_CONSTS[word]
    if word in ADAFRUIT_MINIQR_FUNCS:
        return ADAFRUIT_MINIQR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAFRUIT_MINIQR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAFRUIT_MINIQR_TOKEN.sub(_adafruit_miniqr_replace, text)
