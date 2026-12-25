/*
 * MasGel Project (C) 2026
 * Licensed under GPL-3.0.
 */
package com.metrolist.android.donation

import android.content.Context
import android.content.SharedPreferences
import androidx.annotation.MainThread
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.ProcessLifecycleOwner
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow

/** Process-wide UI reminder. Stores scheduling preferences, never donation data. */
internal object DonationReminder {
    private const val PREFS = "masgel_donation_reminder"
    private const val FIRST_USE = "first_use"
    private const val OPEN_COUNT = "foreground_count"
    private const val LAST_PROMPT = "last_prompt"
    private const val DISABLED = "disabled"

    private var prefs: SharedPreferences? = null
    private var sequence = 0L
    private val foreground = MutableStateFlow(0L)
    val foregroundSession = foreground.asStateFlow()
    private val startupFinished = MutableStateFlow(false)
    val startupCheckFinished = startupFinished.asStateFlow()

    @MainThread
    fun start(context: Context) {
        if (prefs != null) return
        prefs = context.applicationContext.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        ProcessLifecycleOwner.get().lifecycle.addObserver(
            LifecycleEventObserver { _, event ->
                when (event) {
                    Lifecycle.Event.ON_START -> {
                        if (foreground.value == 0L) {
                            recordForeground()
                            foreground.value = ++sequence
                        }
                    }
                    Lifecycle.Event.ON_STOP -> foreground.value = 0L
                    else -> Unit
                }
            },
        )
    }

    @MainThread
    private fun recordForeground() {
        val p = prefs ?: return
        if (p.getBoolean(DISABLED, false)) return
        val now = System.currentTimeMillis()
        val firstUse = p.getLong(FIRST_USE, 0L)
        p.edit()
            .putLong(FIRST_USE, if (firstUse > 0L) firstUse else now)
            .putInt(OPEN_COUNT, DonationReminderPolicy.nextOpenCount(p.getInt(OPEN_COUNT, 0)))
            .apply()
    }

    @MainThread
    fun markStartupCheckFinished() {
        startupFinished.value = true
    }

    /** Check and claim together on the main thread, so recreation cannot repeat a prompt. */
    @MainThread
    fun tryClaim(): Boolean {
        val p = prefs ?: return false
        if (foreground.value == 0L || !startupFinished.value) return false
        val now = System.currentTimeMillis()
        if (!DonationReminderPolicy.eligible(
                now,
                p.getLong(FIRST_USE, 0L),
                p.getInt(OPEN_COUNT, 0),
                p.getLong(LAST_PROMPT, 0L),
                p.getBoolean(DISABLED, false),
            )
        ) return false
        p.edit().putLong(LAST_PROMPT, now).apply()
        return true
    }

    @MainThread
    fun disable() {
        prefs?.edit()
            ?.remove(FIRST_USE)
            ?.remove(OPEN_COUNT)
            ?.remove(LAST_PROMPT)
            ?.putBoolean(DISABLED, true)
            ?.apply()
    }
}
