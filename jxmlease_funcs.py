"""مولّد تلقائياً — مكتبة jxmlease لـ APL.

مكتبة jxmlease للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jxmlease، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JXMLEASE_FUNCS = {
    "جكسمليس_ديكتنود_XML_قاموس_نود": "jxmlease.dictnode.XMLDictNode",
    "جكسمليس_ديكتنود_XML_قاموس_نود_أضف_نود": "jxmlease.dictnode.XMLDictNode.add_node",
    "جكسمليس_ديكتنود_XML_قاموس_نود_بريتيبرينت": "jxmlease.dictnode.XMLDictNode.prettyprint",
    "جكسمليس_ديكتنود_XML_قاموس_نود_ستاندارديز": "jxmlease.dictnode.XMLDictNode.standardize",
    "جكسمليس_كداتانود_كسملكداتا_نود": "jxmlease.cdatanode.XMLCDATANode",
    "جكسمليس_كداتانود_كسملكداتا_نود_أضف_نود": "jxmlease.cdatanode.XMLCDATANode.add_node",
    "جكسمليس_كداتانود_كسملكداتا_نود_ألحق_كداتا": "jxmlease.cdatanode.XMLCDATANode.append_cdata",
    "جكسمليس_كداتانود_كسملكداتا_نود_بريتيبرينت": "jxmlease.cdatanode.XMLCDATANode.prettyprint",
    "جكسمليس_كداتانود_كسملكداتا_نود_جلب_كداتا": "jxmlease.cdatanode.XMLCDATANode.get_cdata",
    "جكسمليس_كداتانود_كسملكداتا_نود_ستاندارديز": "jxmlease.cdatanode.XMLCDATANode.standardize",
    "جكسمليس_كداتانود_كسملكداتا_نود_ضبط_كداتا": "jxmlease.cdatanode.XMLCDATANode.set_cdata",
    "جكسمليس_كسملبارسير_بارس": "jxmlease.xmlparser.parse",
    "جكسمليس_كسملبارسير_بارسير": "jxmlease.xmlparser.Parser",
    "جكسمليس_ليستنود_XML_قائمة_نود": "jxmlease.listnode.XMLListNode",
    "جكسمليس_ليستنود_XML_قائمة_نود_أضف_نود": "jxmlease.listnode.XMLListNode.add_node",
    "جكسمليس_ليستنود_XML_قائمة_نود_بريتيبرينت": "jxmlease.listnode.XMLListNode.prettyprint",
    "جكسمليس_ليستنود_XML_قائمة_نود_ستاندارديز": "jxmlease.listnode.XMLListNode.standardize",
    "جكسمليس_ليستنود_XML_قائمة_نود_قائمة": "jxmlease.listnode.XMLListNode.list",
    "جكسمليس_ليستنود_XML_قائمة_نود_قاموس": "jxmlease.listnode.XMLListNode.dict",
    "جكسمليس_ورديريد_قاموس": "jxmlease.OrderedDict",
    "جكسمليس_يتريبارسير_Q_اسم_سيباراتور": "jxmlease.etreeparser.QNameSeparator",
    "جكسمليس_يتريبارسير_بارس_يتري": "jxmlease.etreeparser.parse_etree",
    "جكسمليس_يتريبارسير_ناميسباك_خطأ": "jxmlease.etreeparser.NamespaceError",
    "جكسمليس_يتريبارسير_يتري_بارسير": "jxmlease.etreeparser.EtreeParser",
    "جكسمليس_يميت_كسمل": "jxmlease.emit_xml",
}

JXMLEASE_CONSTS = {
}

IMPORT_MODULES = ['jxmlease', 'jxmlease.cdatanode', 'jxmlease.dictnode', 'jxmlease.etreeparser', 'jxmlease.listnode', 'jxmlease.xmlparser']
IMPORT_CHECK = r"(?<![\w.])(?:jxmlease)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JXMLEASE_HELP = [
    "# jxmlease - مكتبة jxmlease للغة APL",
]

_JXMLEASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jxmlease_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JXMLEASE_CONSTS:
        return JXMLEASE_CONSTS[word]
    if word in JXMLEASE_FUNCS:
        return JXMLEASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JXMLEASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JXMLEASE_TOKEN.sub(_jxmlease_replace, text)
