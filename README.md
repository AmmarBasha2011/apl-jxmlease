# مكتبة jxmlease للغة APL

مكتبة jxmlease للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jxmlease`.

## التثبيت

```
عمار مكتبة تحميل jxmlease
```

أو من داخل مشروعك:

```apl
استورد jxmlease
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jxmlease`، فلازم تكون متسطبة:

```
pip install jxmlease
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جكسمليس_ديكتنود_XML_قاموس_نود` | `jxmlease.dictnode.XMLDictNode` | دالة |
| `جكسمليس_ديكتنود_XML_قاموس_نود_أضف_نود` | `jxmlease.dictnode.XMLDictNode.add_node` | دالة |
| `جكسمليس_ديكتنود_XML_قاموس_نود_بريتيبرينت` | `jxmlease.dictnode.XMLDictNode.prettyprint` | دالة |
| `جكسمليس_ديكتنود_XML_قاموس_نود_ستاندارديز` | `jxmlease.dictnode.XMLDictNode.standardize` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود` | `jxmlease.cdatanode.XMLCDATANode` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود_أضف_نود` | `jxmlease.cdatanode.XMLCDATANode.add_node` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود_ألحق_كداتا` | `jxmlease.cdatanode.XMLCDATANode.append_cdata` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود_بريتيبرينت` | `jxmlease.cdatanode.XMLCDATANode.prettyprint` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود_جلب_كداتا` | `jxmlease.cdatanode.XMLCDATANode.get_cdata` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود_ستاندارديز` | `jxmlease.cdatanode.XMLCDATANode.standardize` | دالة |
| `جكسمليس_كداتانود_كسملكداتا_نود_ضبط_كداتا` | `jxmlease.cdatanode.XMLCDATANode.set_cdata` | دالة |
| `جكسمليس_كسملبارسير_بارس` | `jxmlease.xmlparser.parse` | دالة |
| `جكسمليس_كسملبارسير_بارسير` | `jxmlease.xmlparser.Parser` | دالة |
| `جكسمليس_ليستنود_XML_قائمة_نود` | `jxmlease.listnode.XMLListNode` | دالة |
| `جكسمليس_ليستنود_XML_قائمة_نود_أضف_نود` | `jxmlease.listnode.XMLListNode.add_node` | دالة |
| `جكسمليس_ليستنود_XML_قائمة_نود_بريتيبرينت` | `jxmlease.listnode.XMLListNode.prettyprint` | دالة |
| `جكسمليس_ليستنود_XML_قائمة_نود_ستاندارديز` | `jxmlease.listnode.XMLListNode.standardize` | دالة |
| `جكسمليس_ليستنود_XML_قائمة_نود_قائمة` | `jxmlease.listnode.XMLListNode.list` | دالة |
| `جكسمليس_ليستنود_XML_قائمة_نود_قاموس` | `jxmlease.listnode.XMLListNode.dict` | دالة |
| `جكسمليس_ورديريد_قاموس` | `jxmlease.OrderedDict` | دالة |
| `جكسمليس_يتريبارسير_Q_اسم_سيباراتور` | `jxmlease.etreeparser.QNameSeparator` | دالة |
| `جكسمليس_يتريبارسير_بارس_يتري` | `jxmlease.etreeparser.parse_etree` | دالة |
| `جكسمليس_يتريبارسير_ناميسباك_خطأ` | `jxmlease.etreeparser.NamespaceError` | دالة |
| `جكسمليس_يتريبارسير_يتري_بارسير` | `jxmlease.etreeparser.EtreeParser` | دالة |
| `جكسمليس_يميت_كسمل` | `jxmlease.emit_xml` | دالة |
