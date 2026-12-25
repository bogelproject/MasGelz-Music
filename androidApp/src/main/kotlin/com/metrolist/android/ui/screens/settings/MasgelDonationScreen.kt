/*
 * MasGel Project (C) 2026
 * Licensed under GPL-3.0.
 */
@file:OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)

package com.metrolist.android.ui.screens.settings

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.metrolist.android.LocalMiniPlayerBottomInset
import com.metrolist.shared.generated.resources.Res
import com.metrolist.shared.generated.resources.back
import com.metrolist.shared.generated.resources.close
import com.metrolist.shared.generated.resources.masgel_donation_title
import com.metrolist.shared.generated.resources.masgel_donation_heading
import com.metrolist.shared.generated.resources.masgel_donation_description
import com.metrolist.shared.generated.resources.masgel_donation_qris
import com.metrolist.shared.generated.resources.masgel_donation_scan
import com.metrolist.shared.generated.resources.masgel_donation_view
import com.metrolist.shared.generated.resources.masgel_donation_download
import com.metrolist.shared.generated.resources.masgel_donation_done
import com.metrolist.shared.generated.resources.masgel_donation_voluntary
import com.metrolist.shared.generated.resources.masgel_donation_thanks
import com.metrolist.shared.generated.resources.masgel_donation_thanks_message
import com.metrolist.shared.generated.resources.masgel_donation_saved
import com.metrolist.shared.generated.resources.masgel_donation_error
import com.metrolist.shared.generated.resources.masgel_donation_unavailable
import com.metrolist.shared.ui.icons.MetrolistIcons
import com.metrolist.shared.ui.settings.LocalSettingsPageHasTopBar
import com.metrolist.shared.ui.settings.LocalSettingsPageBottomPadding
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.jetbrains.compose.resources.stringResource

private const val QRIS_ASSET = "masgel_donation_qris.png"

@Composable
fun MasgelDonationScreen(onNavigateBack: () -> Unit) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val hasParentTopBar = LocalSettingsPageHasTopBar.current
    val bottomInset = if (hasParentTopBar) LocalSettingsPageBottomPadding.current else LocalMiniPlayerBottomInset.current
    var showQr by remember { mutableStateOf(false) }
    var showThanks by remember { mutableStateOf(false) }
    var saving by remember { mutableStateOf(false) }
    var loadFailed by remember { mutableStateOf(false) }
    val savedMessage = stringResource(Res.string.masgel_donation_saved)
    val errorMessage = stringResource(Res.string.masgel_donation_error)
    val bitmap by produceState<Bitmap?>(initialValue = null, key1 = context) {
        try {
            value = withContext(Dispatchers.IO) {
                context.assets.open(QRIS_ASSET).use { BitmapFactory.decodeStream(it) }
            }
            loadFailed = value == null
        } catch (e: CancellationException) {
            throw e
        } catch (_: Exception) {
            loadFailed = true
        }
    }

    // The file chooser is user-initiated; no storage permission, account,
    // donation record, preference, backend, or transaction verification.
    val saveImage = rememberLauncherForActivityResult(ActivityResultContracts.CreateDocument("image/png")) { uri ->
        if (uri == null) return@rememberLauncherForActivityResult
        saving = true
        scope.launch {
            try {
                withContext(Dispatchers.IO) {
                    context.assets.open(QRIS_ASSET).use { input ->
                        checkNotNull(context.contentResolver.openOutputStream(uri, "w")).use { output ->
                            input.copyTo(output)
                        }
                    }
                }
                Toast.makeText(context, savedMessage, Toast.LENGTH_SHORT).show()
            } catch (e: CancellationException) {
                throw e
            } catch (_: Exception) {
                Toast.makeText(context, errorMessage, Toast.LENGTH_LONG).show()
            } finally {
                saving = false
            }
        }
    }

    Scaffold(
        containerColor = MaterialTheme.colorScheme.surface,
        contentWindowInsets = WindowInsets(0),
        topBar = {
            if (!hasParentTopBar) {
                TopAppBar(
                    title = { Text(stringResource(Res.string.masgel_donation_title)) },
                    navigationIcon = {
                        IconButton(onClick = onNavigateBack) {
                            Icon(MetrolistIcons.AutoMirrored.Filled.ArrowBack, stringResource(Res.string.back))
                        }
                    },
                )
            }
        },
    ) { padding ->
        Column(
            modifier = Modifier.fillMaxSize().padding(padding).verticalScroll(rememberScrollState())
                .padding(horizontal = 24.dp, vertical = 24.dp).padding(bottom = bottomInset),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(16.dp),
        ) {
            Icon(MetrolistIcons.Filled.Favorite, contentDescription = null,
                tint = MaterialTheme.colorScheme.primary, modifier = Modifier.size(64.dp))
            Text(stringResource(Res.string.masgel_donation_heading),
                style = MaterialTheme.typography.headlineSmall, textAlign = TextAlign.Center)
            Text(stringResource(Res.string.masgel_donation_description),
                color = MaterialTheme.colorScheme.onSurfaceVariant, textAlign = TextAlign.Center)
            Card(modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.fillMaxWidth().padding(20.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text(stringResource(Res.string.masgel_donation_qris), style = MaterialTheme.typography.titleMedium)
                    Text(stringResource(Res.string.masgel_donation_scan), textAlign = TextAlign.Center)
                    if (loadFailed) {
                        Text(stringResource(Res.string.masgel_donation_unavailable),
                            color = MaterialTheme.colorScheme.error, textAlign = TextAlign.Center)
                    }
                }
            }
            Button(onClick = { showQr = true }, enabled = bitmap != null, modifier = Modifier.fillMaxWidth()) {
                Text(stringResource(Res.string.masgel_donation_view))
            }
            OutlinedButton(
                onClick = {
                    try {
                        saveImage.launch("MasGel-Music-QRIS.png")
                    } catch (_: Exception) {
                        Toast.makeText(context, errorMessage, Toast.LENGTH_LONG).show()
                    }
                },
                enabled = bitmap != null && !saving,
                modifier = Modifier.fillMaxWidth(),
            ) { Text(stringResource(Res.string.masgel_donation_download)) }
            TextButton(onClick = { showThanks = true }, modifier = Modifier.fillMaxWidth()) {
                Text(stringResource(Res.string.masgel_donation_done))
            }
            Text(stringResource(Res.string.masgel_donation_voluntary),
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                textAlign = TextAlign.Center)
        }
    }

    if (showQr) {
        val original = bitmap
        if (original != null) {
            Dialog(
                onDismissRequest = { showQr = false },
                properties = DialogProperties(usePlatformDefaultWidth = false),
            ) {
                Scaffold(
                    modifier = Modifier.fillMaxSize(),
                    containerColor = Color.White,
                    topBar = {
                        TopAppBar(
                            title = { Text(stringResource(Res.string.masgel_donation_qris)) },
                            navigationIcon = {
                                IconButton(onClick = { showQr = false }) {
                                    Icon(MetrolistIcons.AutoMirrored.Filled.ArrowBack, stringResource(Res.string.close))
                                }
                            },
                        )
                    },
                ) { padding ->
                    Box(Modifier.fillMaxSize().padding(padding).background(Color.White),
                        contentAlignment = Alignment.Center) {
                        Image(bitmap = original.asImageBitmap(),
                            contentDescription = stringResource(Res.string.masgel_donation_qris),
                            modifier = Modifier.fillMaxSize().padding(8.dp),
                            contentScale = ContentScale.Fit)
                    }
                }
            }
        }
    }
    if (showThanks) {
        AlertDialog(
            onDismissRequest = { showThanks = false },
            icon = { Icon(MetrolistIcons.Filled.Favorite, contentDescription = null, tint = MaterialTheme.colorScheme.primary) },
            title = { Text(stringResource(Res.string.masgel_donation_thanks)) },
            text = { Text(stringResource(Res.string.masgel_donation_thanks_message)) },
            confirmButton = {
                TextButton(onClick = { showThanks = false }) { Text(stringResource(Res.string.close)) }
            },
        )
    }
}
