"""مولّد تلقائياً — مكتبة bitfields لـ APL.

مكتبة bitfields للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitfields، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITFIELDS_FUNCS = {
    "بيتفيلدس_بيتس_باديد_بيتس": "bitfields.bits.PaddedBits",
    "بيتفيلدس_بيتس_باديد_بيتس_إلى_بايتات": "bitfields.bits.PaddedBits.to_bytes",
    "بيتفيلدس_بيتس_باديد_بيتس_اربط": "bitfields.bits.PaddedBits.join",
    "بيتفيلدس_بيتس_باديد_بيتس_بيت_طول": "bitfields.bits.PaddedBits.bit_length",
    "بيتفيلدس_بيتس_باديد_بيتس_فروم_بايتات": "bitfields.bits.PaddedBits.from_bytes",
    "بيتفيلدس_بيتس_بيتس": "bitfields.bits.Bits",
    "بيتفيلدس_بيتس_بيتس_إلى_بايتات": "bitfields.bits.Bits.to_bytes",
    "بيتفيلدس_بيتس_بيتس_اربط": "bitfields.bits.Bits.join",
    "بيتفيلدس_بيتس_بيتس_بيت_طول": "bitfields.bits.Bits.bit_length",
    "بيتفيلدس_بيتس_بيتس_فروم_بايتات": "bitfields.bits.Bits.from_bytes",
    "بيتفيلدس_بيتس_بيتس_فروم_بيناري": "bitfields.bits.Bits.from_binary",
    "بيتفيلدس_بيتس_بيتس_فروم_هيكس": "bitfields.bits.Bits.from_hex",
    "بيتفيلدس_فيلدس_بيت_فيلد": "bitfields.fields.BitField",
    "بيتفيلدس_فيلدس_بيت_فيلد_فروم_بايتات": "bitfields.fields.BitField.from_bytes",
    "بيتفيلدس_فيلدس_بيت_فيلد_فروم_بيتس": "bitfields.fields.BitField.from_bits",
    "بيتفيلدس_فيلدس_بيت_فيلد_فروم_تدفق": "bitfields.fields.BitField.from_stream",
    "بيتفيلدس_فيلدس_بيت_فيلد_ميتا": "bitfields.fields.BitFieldMeta",
}

BITFIELDS_CONSTS = {
}

IMPORT_MODULES = ['bitfields', 'bitfields.bits', 'bitfields.fields']
IMPORT_CHECK = r"(?<![\w.])(?:bitfields)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITFIELDS_HELP = [
    "# bitfields - مكتبة bitfields للغة APL",
]

_BITFIELDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitfields_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITFIELDS_CONSTS:
        return BITFIELDS_CONSTS[word]
    if word in BITFIELDS_FUNCS:
        return BITFIELDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITFIELDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITFIELDS_TOKEN.sub(_bitfields_replace, text)
