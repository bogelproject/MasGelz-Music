/*
 * MasGel Project (C) 2026
 * Licensed under GPL-3.0.
 */
package com.metrolist.android.donation

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.metrolist.shared.generated.resources.Res
import com.metrolist.shared.generated.resources.masgel_donation_heading
import com.metrolist.shared.generated.resources.masgel_donation_reminder_later
import com.metrolist.shared.generated.resources.masgel_donation_reminder_message
import com.metrolist.shared.generated.resources.masgel_donation_reminder_never
import com.metrolist.shared.generated.resources.masgel_donation_reminder_now
import com.metrolist.shared.generated.resources.masgel_donation_reminder_optional
import com.metrolist.shared.ui.icons.MetrolistIcons
import kotlinx.coroutines.delay
import org.jetbrains.compose.resources.stringResource

@Composable
internal fun DonationReminderPrompt(canShow: Boolean, onDonate: () -> Unit) {
    val context = LocalContext.current
    LaunchedEffect(context) { DonationReminder.start(context) }
    val session by DonationReminder.foregroundSession.collectAsState()
    val startupReady by DonationReminder.startupCheckFinished.collectAsState()
    val eligibleScreen = canShow && startupReady && session != 0L
    var visible by remember(session) { mutableStateOf(false) }

    LaunchedEffect(session, eligibleScreen) {
        if (!eligibleScreen) {
            visible = false
            return@LaunchedEffect
        }
        delay(2500L)
        if (DonationReminder.tryClaim()) visible = true
    }
    if (visible && eligibleScreen) {
        AlertDialog(
            onDismissRequest = { visible = false },
            icon = {
                Icon(
                    MetrolistIcons.Filled.Favorite,
                    contentDescription = null,
                    tint = MaterialTheme.colorScheme.primary,
                )
            },
            title = { Text(stringResource(Res.string.masgel_donation_heading)) },
            text = {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text(stringResource(Res.string.masgel_donation_reminder_message))
                    Text(
                        stringResource(Res.string.masgel_donation_reminder_optional),
                        style = MaterialTheme.typography.bodySmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            },
            confirmButton = {
                Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Button(
                        onClick = { visible = false; onDonate() },
                        modifier = Modifier.fillMaxWidth(),
                    ) { Text(stringResource(Res.string.masgel_donation_reminder_now)) }
                    OutlinedButton(
                        onClick = { visible = false },
                        modifier = Modifier.fillMaxWidth(),
                    ) { Text(stringResource(Res.string.masgel_donation_reminder_later)) }
                    TextButton(
                        onClick = { DonationReminder.disable(); visible = false },
                        modifier = Modifier.fillMaxWidth(),
                    ) { Text(stringResource(Res.string.masgel_donation_reminder_never)) }
                }
            },
        )
    }
}
