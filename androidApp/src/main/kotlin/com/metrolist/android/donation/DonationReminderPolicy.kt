package com.metrolist.android.donation

internal object DonationReminderPolicy {
    const val MIN_OPENS = 10
    const val DAY_MS = 86_400_000L
    const val FIRST_DELAY_MS = 7 * DAY_MS
    const val REPEAT_DELAY_MS = 30 * DAY_MS

    fun eligible(now: Long, firstUse: Long, opens: Int, lastPrompt: Long, disabled: Boolean): Boolean {
        if (disabled || firstUse <= 0L || opens < MIN_OPENS || now < firstUse) return false
        if (now - firstUse < FIRST_DELAY_MS) return false
        return lastPrompt == 0L || (lastPrompt > 0L && now >= lastPrompt && now - lastPrompt >= REPEAT_DELAY_MS)
    }

    fun nextOpenCount(opens: Int): Int = opens.coerceIn(0, MIN_OPENS - 1) + 1
}
