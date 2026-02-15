import dayjs from 'dayjs'
import 'dayjs/locale/zh-cn'
import 'dayjs/locale/en'
import 'dayjs/locale/ar'
import 'dayjs/locale/th'
import 'dayjs/locale/vi'

export type LocaleType = 'zh-CN' | 'en-US' | 'ar-SA' | 'th-TH' | 'vi-VN'

export interface LocaleConfig {
  code: LocaleType
  name: string
  direction: 'ltr' | 'rtl'
  dateFormat: string
  currency: string
  numberFormat: Intl.NumberFormatOptions
}

export const LOCALES: Record<LocaleType, LocaleConfig> = {
  'zh-CN': {
    code: 'zh-CN',
    name: '简体中文',
    direction: 'ltr',
    dateFormat: 'YYYY-MM-DD HH:mm',
    currency: 'CNY',
    numberFormat: { minimumFractionDigits: 2, maximumFractionDigits: 2 }
  },
  'en-US': {
    code: 'en-US',
    name: 'English',
    direction: 'ltr',
    dateFormat: 'MM/DD/YYYY HH:mm',
    currency: 'USD',
    numberFormat: { minimumFractionDigits: 2, maximumFractionDigits: 2 }
  },
  'ar-SA': {
    code: 'ar-SA',
    name: 'العربية',
    direction: 'rtl',
    dateFormat: 'DD/MM/YYYY HH:mm',
    currency: 'SAR',
    numberFormat: { minimumFractionDigits: 2, maximumFractionDigits: 2 }
  },
  'th-TH': {
    code: 'th-TH',
    name: 'ไทย',
    direction: 'ltr',
    dateFormat: 'DD/MM/YYYY HH:mm',
    currency: 'THB',
    numberFormat: { minimumFractionDigits: 2, maximumFractionDigits: 2 }
  },
  'vi-VN': {
    code: 'vi-VN',
    name: 'Tiếng Việt',
    direction: 'ltr',
    dateFormat: 'DD/MM/YYYY HH:mm',
    currency: 'VND',
    numberFormat: { minimumFractionDigits: 0, maximumFractionDigits: 0 }
  }
}

let currentLocale: LocaleType = 'zh-CN'

export function setLocale(locale: LocaleType): void {
  currentLocale = locale
  dayjs.locale(locale === 'zh-CN' ? 'zh-cn' : locale.split('-')[0])
}

export function getLocale(): LocaleType {
  return currentLocale
}

export function getLocaleConfig(): LocaleConfig {
  return LOCALES[currentLocale]
}

export function formatDate(date: string | Date, format?: string): string {
  if (!date) return '-'
  const config = getLocaleConfig()
  const dateFormat = format || config.dateFormat
  return dayjs(date).format(dateFormat)
}

export function formatCurrency(amount: number, currency?: string): string {
  if (amount === null || amount === undefined) return '-'
  const config = getLocaleConfig()
  const currencyCode = currency || config.currency
  
  try {
    return new Intl.NumberFormat(currentLocale, {
      style: 'currency',
      currency: currencyCode,
      ...config.numberFormat
    }).format(amount)
  } catch (error) {
    return `${currencyCode} ${amount.toFixed(2)}`
  }
}

export function formatNumber(num: number, options?: Intl.NumberFormatOptions): string {
  if (num === null || num === undefined) return '-'
  const config = getLocaleConfig()
  
  return new Intl.NumberFormat(currentLocale, {
    ...config.numberFormat,
    ...options
  }).format(num)
}

export function formatPercent(value: number, decimals: number = 2): string {
  if (value === null || value === undefined) return '-'
  return `${(value * 100).toFixed(decimals)}%`
}

export function formatFileSize(bytes: number): string {
  if (bytes === 0) return '0 B'
  const k = 1024
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return `${parseFloat((bytes / Math.pow(k, i)).toFixed(2))} ${sizes[i]}`
}

export function getDirection(): 'ltr' | 'rtl' {
  return getLocaleConfig().direction
}

export function isRTL(): boolean {
  return getLocaleConfig().direction === 'rtl'
}

export function getSupportedLocales(): LocaleConfig[] {
  return Object.values(LOCALES)
}

export function detectBrowserLocale(): LocaleType {
  const browserLang = navigator.language
  const supportedLocales = Object.keys(LOCALES) as LocaleType[]
  
  if (supportedLocales.includes(browserLang as LocaleType)) {
    return browserLang as LocaleType
  }
  
  const langPrefix = browserLang.split('-')[0]
  const matchedLocale = supportedLocales.find(locale => 
    locale.startsWith(langPrefix)
  )
  
  return matchedLocale || 'zh-CN'
}

export function formatRelativeTime(date: string | Date): string {
  if (!date) return '-'
  
  const now = dayjs()
  const target = dayjs(date)
  const diff = now.diff(target, 'minute')
  
  if (diff < 1) return '刚刚'
  if (diff < 60) return `${diff}分钟前`
  
  const hours = Math.floor(diff / 60)
  if (hours < 24) return `${hours}小时前`
  
  const days = Math.floor(hours / 24)
  if (days < 30) return `${days}天前`
  
  const months = Math.floor(days / 30)
  if (months < 12) return `${months}个月前`
  
  const years = Math.floor(months / 12)
  return `${years}年前`
}

export function formatDuration(seconds: number): string {
  if (seconds < 60) return `${seconds}秒`
  
  const minutes = Math.floor(seconds / 60)
  if (minutes < 60) return `${minutes}分钟`
  
  const hours = Math.floor(minutes / 60)
  if (hours < 24) return `${hours}小时`
  
  const days = Math.floor(hours / 24)
  return `${days}天`
}

export function validateLocale(locale: string): locale is LocaleType {
  return Object.keys(LOCALES).includes(locale)
}

export function getLocaleByRegion(region: string): LocaleType {
  const regionLocaleMap: Record<string, LocaleType> = {
    '中国': 'zh-CN',
    '北美': 'en-US',
    '欧洲': 'en-US',
    '中东': 'ar-SA',
    '东南亚': 'vi-VN',
    '日韩': 'en-US',
    '澳新': 'en-US'
  }
  
  return regionLocaleMap[region] || 'zh-CN'
}

export function setLocaleByRegion(region: string): void {
  const locale = getLocaleByRegion(region)
  setLocale(locale)
}