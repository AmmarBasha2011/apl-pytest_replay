Last updated: 2026-12-08

# مكتبة pytest_replay للغة APL

مكتبة pytest_replay للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_replay`.

## التثبيت

```
عمار مكتبة تحميل pytest_replay
```

أو من داخل مشروعك:

```apl
استورد pytest_replay
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_replay`، فلازم تكون متسطبة:

```
pip install pytest-replay
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_ريبلي_بيتيست_ادوبتيون` | `pytest_replay.pytest_addoption` | دالة |
| `بيتيست_ريبلي_بيتيست_حمّل_ينيتيال_كونفتيستس` | `pytest_replay.pytest_load_initial_conftests` | دالة |
| `بيتيست_ريبلي_بيتيست_ريبورت_هيدير` | `pytest_replay.pytest_report_header` | دالة |
| `بيتيست_ريبلي_بيتيست_كونفيجور` | `pytest_replay.pytest_configure` | دالة |
| `بيتيست_ريبلي_ديفير_بلوجين` | `pytest_replay.DeferPlugin` | دالة |
| `بيتيست_ريبلي_ديفير_بلوجين_بيتيست_كونفيجور_نود` | `pytest_replay.DeferPlugin.pytest_configure_node` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين` | `pytest_replay.ReplayPlugin` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين_ألحق_تيست_إلى_سكريبت` | `pytest_replay.ReplayPlugin.append_test_to_script` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين_بيتيست_رونتيست_لوجستارت` | `pytest_replay.ReplayPlugin.pytest_runtest_logstart` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `pytest_replay.ReplayPlugin.pytest_runtest_makereport` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين_بيتيست_كوليكتيون_موديفيتيمس` | `pytest_replay.ReplayPlugin.pytest_collection_modifyitems` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين_ريبلي_ميتاداتا` | `pytest_replay.ReplayPlugin.replay_metadata` | دالة |
| `بيتيست_ريبلي_ريبلي_بلوجين_كلينوب_سكريبتس` | `pytest_replay.ReplayPlugin.cleanup_scripts` | دالة |
| `بيتيست_ريبلي_ريبلي_تيست_معلومات` | `pytest_replay.ReplayTestInfo` | دالة |
| `بيتيست_ريبلي_ريبلي_تيست_معلومات_إلى_كلين_قاموس` | `pytest_replay.ReplayTestInfo.to_clean_dict` | دالة |
