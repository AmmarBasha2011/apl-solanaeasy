"""مولّد تلقائياً — مكتبة solanaeasy لـ APL.

مكتبة solanaeasy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية solanaeasy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOLANAEASY_FUNCS = {
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي": "solanaeasy.async_client.AsyncSolanaEasy",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_أغلق": "solanaeasy.async_client.AsyncSolanaEasy.close",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_إنشاء_بيمينت": "solanaeasy.async_client.AsyncSolanaEasy.create_payment",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_انتظار_فور_كونفيرماتيون": "solanaeasy.async_client.AsyncSolanaEasy.wait_for_confirmation",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_بروسيس_ويبهوك": "solanaeasy.async_client.AsyncSolanaEasy.process_webhook",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_تشيك_ستاتوس": "solanaeasy.async_client.AsyncSolanaEasy.check_status",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_ريجيستير_ويبهوك": "solanaeasy.async_client.AsyncSolanaEasy.register_webhook",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_عند": "solanaeasy.async_client.AsyncSolanaEasy.on",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_فيريفي_ويبهوك_سيجناتور": "solanaeasy.async_client.AsyncSolanaEasy.verify_webhook_signature",
    "سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_قائمة_بيمينتس": "solanaeasy.async_client.AsyncSolanaEasy.list_payments",
    "سولانا_إيزي_كلينت_سولانا_يسي": "solanaeasy.client.SolanaEasy",
    "سولانا_إيزي_كلينت_سولانا_يسي_أغلق": "solanaeasy.client.SolanaEasy.close",
    "سولانا_إيزي_كلينت_سولانا_يسي_إنشاء_بيمينت": "solanaeasy.client.SolanaEasy.create_payment",
    "سولانا_إيزي_كلينت_سولانا_يسي_انتظار_فور_كونفيرماتيون": "solanaeasy.client.SolanaEasy.wait_for_confirmation",
    "سولانا_إيزي_كلينت_سولانا_يسي_بروسيس_ويبهوك": "solanaeasy.client.SolanaEasy.process_webhook",
    "سولانا_إيزي_كلينت_سولانا_يسي_تشيك_ستاتوس": "solanaeasy.client.SolanaEasy.check_status",
    "سولانا_إيزي_كلينت_سولانا_يسي_ريجيستير_ويبهوك": "solanaeasy.client.SolanaEasy.register_webhook",
    "سولانا_إيزي_كلينت_سولانا_يسي_ريفوند": "solanaeasy.client.SolanaEasy.refund",
    "سولانا_إيزي_كلينت_سولانا_يسي_عند": "solanaeasy.client.SolanaEasy.on",
    "سولانا_إيزي_كلينت_سولانا_يسي_فيريفي_ويبهوك_سيجناتور": "solanaeasy.client.SolanaEasy.verify_webhook_signature",
    "سولانا_إيزي_كلينت_سولانا_يسي_قائمة_بيمينتس": "solanaeasy.client.SolanaEasy.list_payments",
    "سولانا_إيزي_موديلس_بيمينت_ريسيبت": "solanaeasy.models.PaymentReceipt",
    "سولانا_إيزي_موديلس_بيمينت_ستاتوس": "solanaeasy.models.PaymentStatus",
    "سولانا_إيزي_موديلس_بيمينت_سيسيون": "solanaeasy.models.PaymentSession",
    "سولانا_إيزي_موديلس_ويبهوك_يفينت": "solanaeasy.models.WebhookEvent",
    "سولانا_إيزي_يكسيبتيونس_انتظار_مهلة": "solanaeasy.exceptions.WaitTimeout",
    "سولانا_إيزي_يكسيبتيونس_اوثينتيكاتيون_خطأ": "solanaeasy.exceptions.AuthenticationError",
    "سولانا_إيزي_يكسيبتيونس_بيمينت_خطأ": "solanaeasy.exceptions.PaymentError",
    "سولانا_إيزي_يكسيبتيونس_ترانساكتيون_منتهي": "solanaeasy.exceptions.TransactionExpired",
    "سولانا_إيزي_يكسيبتيونس_سولانا_يسي_خطأ": "solanaeasy.exceptions.SolanaEasyError",
    "سولانا_إيزي_يكسيبتيونس_سيسيون_نوت_فاوند_خطأ": "solanaeasy.exceptions.SessionNotFoundError",
    "سولانا_إيزي_يكسيبتيونس_معدل_حد_خطأ": "solanaeasy.exceptions.RateLimitError",
    "سولانا_إيزي_يكسيبتيونس_نيتورك_كونجيستيون": "solanaeasy.exceptions.NetworkCongestion",
    "سولانا_إيزي_يكسيبتيونس_ويبهوك_خطأ": "solanaeasy.exceptions.WebhookError",
    "سولانا_إيزي_يكسيبتيونس_ينسوفيسينت_فوندس": "solanaeasy.exceptions.InsufficientFunds",
}

SOLANAEASY_CONSTS = {
}

IMPORT_MODULES = ['solanaeasy', 'solanaeasy.async_client', 'solanaeasy.client', 'solanaeasy.exceptions', 'solanaeasy.models']
IMPORT_CHECK = r"(?<![\w.])(?:solanaeasy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOLANAEASY_HELP = [
    "# solanaeasy - مكتبة solanaeasy للغة APL",
]

_SOLANAEASY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _solanaeasy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOLANAEASY_CONSTS:
        return SOLANAEASY_CONSTS[word]
    if word in SOLANAEASY_FUNCS:
        return SOLANAEASY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOLANAEASY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOLANAEASY_TOKEN.sub(_solanaeasy_replace, text)
