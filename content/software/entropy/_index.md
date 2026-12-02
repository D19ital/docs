---
title: Entropy
weight: 0
bookCollapseSection: true
cascade:
  type: docs
---

[Entropy](https://entropy.tools/ru/) — приложение Ergohaven для настройки устройств с совместимым интерфейсом Vial-QMK или Vial-RMK на Windows, macOS и Linux

Эта документация описывает Entropy 0.7 и общие инструменты приложения, а не все настройки отдельных моделей клавиатур

{{< cards cols="2" >}}
  {{< card link="getting-started" title="Начало работы" subtitle="Установка, подключение и первое назначение" >}}
  {{< card link="layouts" title="Раскладка" subtitle="Клавиши, слои, резервные копии и индикатор" >}}
  {{< card link="universal-symbols" title="Универсальные символы" subtitle="Пунктуация в английской и русской раскладках" >}}
  {{< card link="macros-and-combos" title="Макросы и комбинации" subtitle="Macros, Tap Dance и Combo" >}}
  {{< card link="advanced" title="Дополнительно" subtitle="Text Expander, тренажёр и Key Overrides" >}}
  {{< card link="settings" title="Настройки" subtitle="Параметры приложения, легенды и обновления" >}}
  {{< card link="troubleshooting" title="Решение проблем" subtitle="Подключение, импорт и диагностика" >}}
{{< /cards >}}

## Совместимость

Для настройки раскладки подключите устройство с совместимым Vial-интерфейсом по USB или через поддерживаемое прошивкой Bluetooth-подключение

Набор действий, число слоёв и доступность макросов, Tap Dance, Combo, Key Overrides и универсальных символов зависят от прошивки — наличие Entropy 0.7 само по себе не добавляет эти функции устройству

Text Expander и тренажёр печати работают на компьютере, их настройка описана отдельно от возможностей клавиатуры

## Переход на 0.7

При обновлении с 0.6.0 скачайте приложение [вручную со страницы релиза](https://github.com/ergohaven/entropy/releases/tag/v0.7) и замените старую сборку — встроенный updater 0.6.0 не распознаёт двухкомпонентный тег `v0.7`

Перед обновлением сохраните раскладку в `.entlayout` и экспортируйте настройки приложения
