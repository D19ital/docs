---
title: Быстрый старт
weight: 1
aliases:
  - /software/entropy/getting-started/installation/
  - /software/entropy/getting-started/connection/
  - /software/entropy/getting-started/quick-start/
  - /software/entropy/installation/
  - /software/entropy/quick-start/
---

{{% steps %}}

### Установите Entropy

{{< details title="Установка для Windows, macOS и Linux" closed="true" >}}

Скачайте сборку [Entropy](https://entropy.tools/) для своей системы

{{< entropy-tabs label="Операционная система" >}}
{{< entropy-tab title="Windows" >}}

Сохраните `.exe` в удобную папку и запустите

Если приложение сообщает об отсутствии компонентов Visual C++, установите [Microsoft Visual C++ v14 x64 Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)

{{< /entropy-tab >}}
{{< entropy-tab title="macOS" >}}

1. Выберите `arm64` для Mac с Apple Silicon или `x86_64` для Mac с Intel
2. Откройте `.dmg` и перетащите Entropy в папку **Программы**
3. Запустите Entropy из этой папки

Если macOS блокирует первый запуск, откройте **Системные настройки → Конфиденциальность и безопасность** и разрешите запуск Entropy

{{< /entropy-tab >}}
{{< entropy-tab title="Linux" >}}

Выберите сборку x86_64 для своей системы:

- AppImage — запуск без установки
- `.deb` — Debian и Ubuntu
- `.rpm` — Fedora и openSUSE
- `.pkg.tar.zst` — Arch

Для AppImage разрешите запуск файла в его свойствах и откройте его — требуется glibc 2.35 или новее

Нативный пакет установите через менеджер пакетов своего дистрибутива

{{< /entropy-tab >}}
{{< /entropy-tabs >}}

{{< /details >}}

### Подключите устройство

{{< details title="Подключение по USB и Bluetooth" closed="true" >}}

{{< entropy-tabs label="Способ подключения" >}}
{{< entropy-tab title="USB" >}}

1. Подключите клавиатуру кабелем с передачей данных
2. Откройте Entropy
3. Дождитесь появления раскладки

Одно устройство открывается автоматически — если их несколько, выберите нужное в меню **Раскладка**

{{< /entropy-tab >}}
{{< entropy-tab title="Bluetooth" >}}

1. Подключите клавиатуру в настройках Bluetooth вашей системы
2. Выберите её Bluetooth-подключение в Entropy
3. Дождитесь загрузки раскладки

Если устройство отображается и по USB, и по Bluetooth, выберите нужное подключение

{{< /entropy-tab >}}
{{< /entropy-tabs >}}

Не отключайте клавиатуру и не переключайте устройство до завершения загрузки

{{< /details >}}

### Пройдите интерактивный тур

{{< details title="Знакомство с интерфейсом Entropy" closed="true" >}}

Откройте **Настройки → Настройки приложения → Интерактивный тур**

Тур познакомит с интерфейсом Entropy и основными возможностями приложения — следуйте подсказкам на экране

{{< /details >}}

{{% /steps %}}
