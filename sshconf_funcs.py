"""مولّد تلقائياً — مكتبة sshconf لـ APL.

مكتبة sshconf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sshconf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SSHCONF_FUNCS = {
    "سشكونف_إعداد_سطر": "sshconf.ConfigLine",
    "سشكونف_اقرأ_سش_إعداد": "sshconf.read_ssh_config",
    "سشكونف_اقرأ_سش_إعداد_ملف": "sshconf.read_ssh_config_file",
    "سشكونف_سش_إعداد": "sshconf.SshConfig",
    "سشكونف_سش_إعداد_أضف": "sshconf.SshConfig.add",
    "سشكونف_سش_إعداد_إعداد": "sshconf.SshConfig.config",
    "سشكونف_سش_إعداد_احذف": "sshconf.SshConfig.remove",
    "سشكونف_سش_إعداد_اكتب": "sshconf.SshConfig.write",
    "سشكونف_سش_إعداد_رينام": "sshconf.SshConfig.rename",
    "سشكونف_سش_إعداد_ساف": "sshconf.SshConfig.save",
    "سشكونف_سش_إعداد_ضبط": "sshconf.SshConfig.set",
    "سشكونف_سش_إعداد_ملف": "sshconf.SshConfigFile",
    "سشكونف_سش_إعداد_ملف_أضف": "sshconf.SshConfigFile.add",
    "سشكونف_سش_إعداد_ملف_إعداد": "sshconf.SshConfigFile.config",
    "سشكونف_سش_إعداد_ملف_احذف": "sshconf.SshConfigFile.remove",
    "سشكونف_سش_إعداد_ملف_اكتب": "sshconf.SshConfigFile.write",
    "سشكونف_سش_إعداد_ملف_بارس": "sshconf.SshConfigFile.parse",
    "سشكونف_سش_إعداد_ملف_رينام": "sshconf.SshConfigFile.rename",
    "سشكونف_سش_إعداد_ملف_ضبط": "sshconf.SshConfigFile.set",
    "سشكونف_سش_إعداد_ملف_هوست": "sshconf.SshConfigFile.host",
    "سشكونف_سش_إعداد_ملف_هوستس": "sshconf.SshConfigFile.hosts",
    "سشكونف_سش_إعداد_ملف_ونسيت": "sshconf.SshConfigFile.unset",
    "سشكونف_سش_إعداد_هوست": "sshconf.SshConfig.host",
    "سشكونف_سش_إعداد_هوستس": "sshconf.SshConfig.hosts",
    "سشكونف_سش_إعداد_ونسيت": "sshconf.SshConfig.unset",
    "سشكونف_يمبتي_سش_إعداد_ملف": "sshconf.empty_ssh_config_file",
}

SSHCONF_CONSTS = {
}

IMPORT_MODULES = ['sshconf']
IMPORT_CHECK = r"(?<![\w.])(?:sshconf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SSHCONF_HELP = [
    "# sshconf - مكتبة sshconf للغة APL",
]

_SSHCONF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sshconf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SSHCONF_CONSTS:
        return SSHCONF_CONSTS[word]
    if word in SSHCONF_FUNCS:
        return SSHCONF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SSHCONF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SSHCONF_TOKEN.sub(_sshconf_replace, text)
