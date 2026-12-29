Last updated: 2026-12-17

# مكتبة percy للغة APL

مكتبة percy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `percy`.

## التثبيت

```
عمار مكتبة تحميل percy
```

أو من داخل مشروعك:

```apl
استورد percy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `percy`، فلازم تكون متسطبة:

```
pip install percy
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيرسي_إعداد_إعداد` | `percy.config.Config` | دالة |
| `بيرسي_رونير_رونير` | `percy.runner.Runner` | دالة |
| `بيرسي_رونير_رونير_سنابشوت` | `percy.runner.Runner.snapshot` | دالة |
| `بيرسي_رونير_رونير_فيناليز_بويلد` | `percy.runner.Runner.finalize_build` | دالة |
| `بيرسي_رونير_رونير_ينيتياليز_بويلد` | `percy.runner.Runner.initialize_build` | دالة |
| `بيرسي_ريساورك_ريساورك` | `percy.resource.Resource` | دالة |
| `بيرسي_ريساورك_ريساورك_سيرياليز` | `percy.resource.Resource.serialize` | دالة |
| `بيرسي_ريساورك_لودير_أساس_ريساورك_لودير` | `percy.resource_loader.BaseResourceLoader` | دالة |
| `بيرسي_ريساورك_لودير_ريساورك_لودير` | `percy.resource_loader.ResourceLoader` | دالة |
| `بيرسي_كلينت_كلينت` | `percy.client.Client` | دالة |
| `بيرسي_كلينت_كلينت_إنشاء_بويلد` | `percy.client.Client.create_build` | دالة |
| `بيرسي_كلينت_كلينت_إنشاء_سنابشوت` | `percy.client.Client.create_snapshot` | دالة |
| `بيرسي_كلينت_كلينت_فيناليز_بويلد` | `percy.client.Client.finalize_build` | دالة |
| `بيرسي_كلينت_كلينت_فيناليز_سنابشوت` | `percy.client.Client.finalize_snapshot` | دالة |
| `بيرسي_كلينت_كلينت_وبلود_ريساورك` | `percy.client.Client.upload_resource` | دالة |
| `بيرسي_كونيكتيون_كونيكتيون` | `percy.connection.Connection` | دالة |
| `بيرسي_كونيكتيون_كونيكتيون_بوست` | `percy.connection.Connection.post` | دالة |
| `بيرسي_كونيكتيون_كونيكتيون_جلب` | `percy.connection.Connection.get` | دالة |
| `بيرسي_وتيلس_أساس_64_ينكود` | `percy.utils.base64encode` | دالة |
| `بيرسي_وتيلس_برينت_خطأ` | `percy.utils.print_error` | دالة |
| `بيرسي_وتيلس_شا_256_هاش` | `percy.utils.sha256hash` | دالة |
| `بيرسي_وسير_اجينت_وسير_اجينت` | `percy.user_agent.UserAgent` | دالة |
| `بيرسي_يرورس_اوث_خطأ` | `percy.errors.AuthError` | دالة |
| `بيرسي_يرورس_خطأ` | `percy.errors.Error` | دالة |
| `بيرسي_يرورس_ريبو_نوت_فاوند_خطأ` | `percy.errors.RepoNotFoundError` | دالة |
| `بيرسي_يرورس_ونينيتياليزيد_بويلد_خطأ` | `percy.errors.UninitializedBuildError` | دالة |
| `بيرسي_ينفيرونمينت_بويلدكيت_ينفيرونمينت` | `percy.environment.BuildkiteEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_ترافيس_ينفيرونمينت` | `percy.environment.TravisEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_جيتلاب_ينفيرونمينت` | `percy.environment.GitlabEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_جينكينس_ينفيرونمينت` | `percy.environment.JenkinsEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_درون_ينفيرونمينت` | `percy.environment.DroneEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_سيركل_ينفيرونمينت` | `percy.environment.CircleEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_سيمافور_ينفيرونمينت` | `percy.environment.SemaphoreEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_كوديشيب_ينفيرونمينت` | `percy.environment.CodeshipEnvironment` | دالة |
| `بيرسي_ينفيرونمينت_ينفيرونمينت` | `percy.environment.Environment` | دالة |
| `بيرسي_ريساورك_لودير_MAX_حجم_ملف_BYTES` | `percy.resource_loader.MAX_FILESIZE_BYTES` | ثابت |
| `بيرسي_ينفيرونمينت_GIT_كوميت_فورمات` | `percy.environment.GIT_COMMIT_FORMAT` | ثابت |
