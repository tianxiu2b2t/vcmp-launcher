import { createI18n } from "vue-i18n"
import enUS from './locates/en-US.json'

export const i18n = createI18n({
    legacy: false,
    locale: 'zn-CN', 
    fallbackLocale: 'en-US',
    messages: {
        'en-US': enUS,
        'zh-CN': {}
    }
})

type Locale = 'en-US' | 'zh-CN' // 可以添加更多支持的语言

export async function setLocale(locale: Locale) {
    if (!i18n.global.availableLocales.includes(locale) || !!i18n.global.messages.value[locale]) {
        const messages = await import(`./locates/${locale}.json`)
        console.log(messages, locale)
        i18n.global.setLocaleMessage(locale, messages.default)
    }
    i18n.global.locale.value = locale
}

// use zh-CN
await setLocale('zh-CN')