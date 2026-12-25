package com.metrolist.android.donation

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class DonationReminderPolicyTest {
    private val p = DonationReminderPolicy
    private val first = 1_800_000_000_000L
    private val seven = first + p.FIRST_DELAY_MS
    private val thirty = seven + p.REPEAT_DELAY_MS

    @Test
    fun bothThresholdsRequired() {
        assertFalse(p.eligible(first, first, 10, 0, false))
        assertFalse(p.eligible(seven - 1, first, 10, 0, false))
        assertFalse(p.eligible(seven, first, 9, 0, false))
        assertTrue(p.eligible(seven, first, 10, 0, false))
    }

    @Test
    fun cooldownAndOptOut() {
        assertFalse(p.eligible(thirty - 1, first, 10, seven, false))
        assertTrue(p.eligible(thirty, first, 10, seven, false))
        assertFalse(p.eligible(thirty, first, 10, seven, true))
    }

    @Test
    fun invalidTimeDoesNotPrompt() {
        assertFalse(p.eligible(first - 1, first, 10, 0, false))
        assertFalse(p.eligible(seven, first, 10, seven + 1, false))
        assertFalse(p.eligible(seven, 0, 10, 0, false))
    }

    @Test
    fun foregroundCountIsBounded() {
        assertEquals(1, p.nextOpenCount(0))
        assertEquals(10, p.nextOpenCount(9))
        assertEquals(10, p.nextOpenCount(10))
        assertEquals(10, p.nextOpenCount(Int.MAX_VALUE))
    }
}
