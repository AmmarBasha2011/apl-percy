"""مولّد تلقائياً — مكتبة percy لـ APL.

مكتبة percy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية percy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERCY_FUNCS = {
    "بيرسي_إعداد_إعداد": "percy.config.Config",
    "بيرسي_رونير_رونير": "percy.runner.Runner",
    "بيرسي_رونير_رونير_سنابشوت": "percy.runner.Runner.snapshot",
    "بيرسي_رونير_رونير_فيناليز_بويلد": "percy.runner.Runner.finalize_build",
    "بيرسي_رونير_رونير_ينيتياليز_بويلد": "percy.runner.Runner.initialize_build",
    "بيرسي_ريساورك_ريساورك": "percy.resource.Resource",
    "بيرسي_ريساورك_ريساورك_سيرياليز": "percy.resource.Resource.serialize",
    "بيرسي_ريساورك_لودير_أساس_ريساورك_لودير": "percy.resource_loader.BaseResourceLoader",
    "بيرسي_ريساورك_لودير_ريساورك_لودير": "percy.resource_loader.ResourceLoader",
    "بيرسي_كلينت_كلينت": "percy.client.Client",
    "بيرسي_كلينت_كلينت_إنشاء_بويلد": "percy.client.Client.create_build",
    "بيرسي_كلينت_كلينت_إنشاء_سنابشوت": "percy.client.Client.create_snapshot",
    "بيرسي_كلينت_كلينت_فيناليز_بويلد": "percy.client.Client.finalize_build",
    "بيرسي_كلينت_كلينت_فيناليز_سنابشوت": "percy.client.Client.finalize_snapshot",
    "بيرسي_كلينت_كلينت_وبلود_ريساورك": "percy.client.Client.upload_resource",
    "بيرسي_كونيكتيون_كونيكتيون": "percy.connection.Connection",
    "بيرسي_كونيكتيون_كونيكتيون_بوست": "percy.connection.Connection.post",
    "بيرسي_كونيكتيون_كونيكتيون_جلب": "percy.connection.Connection.get",
    "بيرسي_وتيلس_أساس_64_ينكود": "percy.utils.base64encode",
    "بيرسي_وتيلس_برينت_خطأ": "percy.utils.print_error",
    "بيرسي_وتيلس_شا_256_هاش": "percy.utils.sha256hash",
    "بيرسي_وسير_اجينت_وسير_اجينت": "percy.user_agent.UserAgent",
    "بيرسي_يرورس_اوث_خطأ": "percy.errors.AuthError",
    "بيرسي_يرورس_خطأ": "percy.errors.Error",
    "بيرسي_يرورس_ريبو_نوت_فاوند_خطأ": "percy.errors.RepoNotFoundError",
    "بيرسي_يرورس_ونينيتياليزيد_بويلد_خطأ": "percy.errors.UninitializedBuildError",
    "بيرسي_ينفيرونمينت_بويلدكيت_ينفيرونمينت": "percy.environment.BuildkiteEnvironment",
    "بيرسي_ينفيرونمينت_ترافيس_ينفيرونمينت": "percy.environment.TravisEnvironment",
    "بيرسي_ينفيرونمينت_جيتلاب_ينفيرونمينت": "percy.environment.GitlabEnvironment",
    "بيرسي_ينفيرونمينت_جينكينس_ينفيرونمينت": "percy.environment.JenkinsEnvironment",
    "بيرسي_ينفيرونمينت_درون_ينفيرونمينت": "percy.environment.DroneEnvironment",
    "بيرسي_ينفيرونمينت_سيركل_ينفيرونمينت": "percy.environment.CircleEnvironment",
    "بيرسي_ينفيرونمينت_سيمافور_ينفيرونمينت": "percy.environment.SemaphoreEnvironment",
    "بيرسي_ينفيرونمينت_كوديشيب_ينفيرونمينت": "percy.environment.CodeshipEnvironment",
    "بيرسي_ينفيرونمينت_ينفيرونمينت": "percy.environment.Environment",
}

PERCY_CONSTS = {
    "بيرسي_ريساورك_لودير_MAX_حجم_ملف_BYTES": "percy.resource_loader.MAX_FILESIZE_BYTES",
    "بيرسي_ينفيرونمينت_GIT_كوميت_فورمات": "percy.environment.GIT_COMMIT_FORMAT",
}

IMPORT_MODULES = ['percy', 'percy.client', 'percy.config', 'percy.connection', 'percy.environment', 'percy.errors', 'percy.resource', 'percy.resource_loader', 'percy.runner', 'percy.user_agent', 'percy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:percy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERCY_HELP = [
    "# percy - مكتبة percy للغة APL",
]

_PERCY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _percy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERCY_CONSTS:
        return PERCY_CONSTS[word]
    if word in PERCY_FUNCS:
        return PERCY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERCY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERCY_TOKEN.sub(_percy_replace, text)
