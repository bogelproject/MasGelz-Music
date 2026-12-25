package com.metrolist.shared.ui.settings

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.uikit.LocalUIViewController
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.metrolist.shared.BuildConfig
import com.metrolist.shared.generated.resources.*
import io.ktor.client.HttpClient
import io.ktor.client.engine.darwin.Darwin
import io.ktor.client.plugins.HttpTimeout
import io.ktor.client.request.get
import io.ktor.client.statement.bodyAsText
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.launch
import kotlinx.coroutines.delay
import platform.Foundation.NSDate
import platform.Foundation.NSUserDefaults
import platform.Foundation.timeIntervalSince1970
import kotlinx.serialization.json.*
import org.jetbrains.compose.resources.ExperimentalResourceApi
import org.jetbrains.compose.resources.painterResource
import org.jetbrains.compose.resources.stringResource

private const val QRIS_FILE = "files/masgel_donation_qris.png"
private const val SOURCE = "https://raw.githubusercontent.com/bogelproject/MasGelz-Music/ios-development/masgel/ios/masgel-altstore.json"
private const val RELEASES = "https://github.com/bogelproject/MasGelz-Music/releases"
private const val BUNDLE = "com.bogelproject.music"

@OptIn(ExperimentalResourceApi::class)
@Composable
internal fun IosMasgelDonationPage() {
    val presenter = LocalUIViewController.current
    val scope = rememberCoroutineScope()
    var full by remember { mutableStateOf(false) }
    var thanks by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf(false) }
    var sharing by remember { mutableStateOf(false) }
    val poster = painterResource(Res.drawable.masgel_donation_qris)
    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState())
            .padding(horizontal = 20.dp, vertical = 16.dp)
            .padding(bottom = LocalSettingsPageBottomPadding.current),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Text(stringResource(Res.string.masgel_donation_heading), style = MaterialTheme.typography.headlineSmall)
        Text(stringResource(Res.string.masgel_donation_description))
        Text(stringResource(Res.string.masgel_donation_voluntary), color = MaterialTheme.colorScheme.onSurfaceVariant)
        Image(poster, stringResource(Res.string.masgel_donation_qris), Modifier.fillMaxWidth().heightIn(max = 420.dp).background(Color.White), contentScale = ContentScale.Fit)
        Text(stringResource(Res.string.masgel_donation_scan))
        OutlinedButton(onClick = { full = true }, modifier = Modifier.fillMaxWidth()) {
            Text(stringResource(Res.string.masgel_donation_view))
        }
        OutlinedButton(enabled = !sharing, onClick = {
            sharing = true
            scope.launch {
                try {
                    IosNativeFiles.shareOriginalPng(presenter, Res.readBytes(QRIS_FILE))
                } catch (e: CancellationException) {
                    throw e
                } catch (_: Exception) {
                    error = true
                } finally {
                    sharing = false
                }
            }
        }, modifier = Modifier.fillMaxWidth()) {
            Text(stringResource(Res.string.masgel_donation_download))
        }
        Button(onClick = { thanks = true }, modifier = Modifier.fillMaxWidth()) {
            Text(stringResource(Res.string.masgel_donation_done))
        }
    }
    if (full) {
        Dialog(onDismissRequest = { full = false }, properties = DialogProperties(usePlatformDefaultWidth = false)) {
            Surface(Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.surface) {
                Column(Modifier.fillMaxSize().padding(12.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    TextButton(onClick = { full = false }) { Text(stringResource(Res.string.back)) }
                    Image(poster, stringResource(Res.string.masgel_donation_qris), Modifier.fillMaxWidth().weight(1f).background(Color.White), contentScale = ContentScale.Fit)
                }
            }
        }
    }
    if (thanks || error) {
        AlertDialog(
            onDismissRequest = { thanks = false; error = false },
            title = { Text(stringResource(if (thanks) Res.string.masgel_donation_thanks else Res.string.masgel_donation_error)) },
            text = { if (thanks) Text(stringResource(Res.string.masgel_donation_thanks_message)) },
            confirmButton = { TextButton(onClick = { thanks = false; error = false }) { Text(stringResource(Res.string.back)) } },
        )
    }
}

private fun versionParts(value: String): List<Int>? =
    value.split(".").takeIf { it.size == 3 }?.map { it.toIntOrNull() ?: return null }
        ?.takeIf { parts -> parts.all { it >= 0 } }

private fun newer(candidate: String, installed: String): Boolean {
    val a = versionParts(candidate) ?: return false
    val b = versionParts(installed) ?: return false
    return a.indices.firstOrNull { a[it] != b[it] }?.let { a[it] > b[it] } ?: false
}

private suspend fun fetchPublishedIosVersion(): String? {
    val client = HttpClient(Darwin) {
        expectSuccess = true
        install(HttpTimeout) { requestTimeoutMillis = 15000; connectTimeoutMillis = 10000 }
    }
    try {
        val source = Json.parseToJsonElement(client.get(SOURCE).bodyAsText()).jsonObject
        val apps = source["apps"]?.jsonArray ?: error("Missing apps")
        val app = apps.firstOrNull { it.jsonObject["bundleIdentifier"]?.jsonPrimitive?.content == BUNDLE }
            ?.jsonObject ?: error("Missing bundle")
        val versions = app["versions"]?.jsonArray ?: error("Missing versions")
        return versions.map { it.jsonObject }.firstOrNull { v ->
            val version = v["version"]?.jsonPrimitive?.content ?: return@firstOrNull false
            val url = v["downloadURL"]?.jsonPrimitive?.content ?: return@firstOrNull false
            val digest = v["sha256"]?.jsonPrimitive?.content ?: return@firstOrNull false
            versionParts(version) != null &&
                url == "$RELEASES/download/ios-v$version/MasGel-Music-iOS-v$version-unsigned.ipa" &&
                digest.matches(Regex("[a-fA-F0-9]{64}"))
        }?.get("version")?.jsonPrimitive?.content
    } finally { client.close() }
}

@Composable
internal fun IosMasgelUpdatePage() {
    val uri = LocalUriHandler.current
    val scope = rememberCoroutineScope()
    var busy by remember { mutableStateOf(false) }
    var checked by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    var latest by remember { mutableStateOf<String?>(null) }
    val installed = BuildConfig.APP_VERSION.substringBefore("-").substringBefore("+")
    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(20.dp)
            .padding(bottom = LocalSettingsPageBottomPadding.current),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Text(stringResource(Res.string.masgel_ios_installed, installed), style = MaterialTheme.typography.titleLarge)
        Text(stringResource(Res.string.masgel_ios_update_description))
        Button(enabled = !busy, modifier = Modifier.fillMaxWidth(), onClick = {
            busy = true; failed = false; checked = false; latest = null
            scope.launch {
                try { latest = fetchPublishedIosVersion(); checked = true }
                catch (e: CancellationException) { throw e }
                catch (_: Exception) { failed = true }
                finally { busy = false }
            }
        }) { Text(stringResource(Res.string.masgel_ios_check_update)) }
        if (busy) CircularProgressIndicator()
        if (failed) Text(stringResource(Res.string.masgel_ios_feed_unavailable))
        if (checked) {
            val found = latest
            Text(when {
                found == null -> stringResource(Res.string.masgel_ios_feed_unavailable)
                newer(found, installed) -> stringResource(Res.string.masgel_ios_update_found, found)
                else -> stringResource(Res.string.masgel_ios_up_to_date)
            })
        }
        Text(stringResource(Res.string.masgel_ios_source_label), style = MaterialTheme.typography.titleMedium)
        SelectionContainer { Text(SOURCE) }
        OutlinedButton(modifier = Modifier.fillMaxWidth(), onClick = {
            runCatching { uri.openUri(RELEASES) }
        }) { Text(stringResource(Res.string.masgel_ios_releases)) }
    }
}

private const val DAY_SECONDS = 86400.0
private const val FIRST = "masgelDonationFirstUse"
private const val OPENS = "masgelDonationOpens"
private const val LAST = "masgelDonationLastPrompt"
private const val DISABLED = "masgelDonationDisabled"
private const val LAST_UPDATE = "masgelIosLastUpdatePrompt"

private fun donationEligible(now: Double, first: Double, opens: Long, last: Double, disabled: Boolean): Boolean =
    !disabled && first > 0 && now >= first && opens >= 10 &&
        now - first >= 7 * DAY_SECONDS &&
        (last == 0.0 || (last > 0 && now >= last && now - last >= 30 * DAY_SECONDS))

@Composable
internal fun IosMasgelPrompts(active: Boolean, idle: Boolean, donate: () -> Unit, updates: () -> Unit) {
    val defaults = remember { NSUserDefaults.standardUserDefaults }
    var checked by remember { mutableStateOf(false) }
    var latest by remember { mutableStateOf<String?>(null) }
    var updatePrompt by remember { mutableStateOf<String?>(null) }
    var donationPrompt by remember { mutableStateOf(false) }
    var counted by remember { mutableStateOf(false) }
    val installed = BuildConfig.APP_VERSION.substringBefore("-").substringBefore("+")
    LaunchedEffect(active) {
        if (!active) {
            counted = false
            checked = false
            latest = null
            return@LaunchedEffect
        }
        if (!counted) {
            counted = true
            if (!defaults.boolForKey(DISABLED)) {
                if (defaults.doubleForKey(FIRST) <= 0) defaults.setDouble(NSDate().timeIntervalSince1970, forKey = FIRST)
                defaults.setInteger((defaults.integerForKey(OPENS).coerceIn(0L, 9L) + 1L), forKey = OPENS)
            }
        }
        delay(1500)
        try { latest = fetchPublishedIosVersion() }
        catch (e: CancellationException) { throw e }
        catch (_: Exception) { latest = null }
        checked = true
    }
    LaunchedEffect(active, idle, checked, latest, updatePrompt, donationPrompt) {
        if (!active || !idle) {
            updatePrompt = null
            donationPrompt = false
            return@LaunchedEffect
        }
        if (!checked || updatePrompt != null || donationPrompt) return@LaunchedEffect
        delay(3000)
        val version = latest
        if (version != null && newer(version, installed)) {
            if (defaults.stringForKey(LAST_UPDATE) != version) {
                defaults.setObject(version, forKey = LAST_UPDATE)
                updatePrompt = version
            }
            return@LaunchedEffect
        }
        // Conservative: do not ask for donations if the update source could not be checked.
        if (version == null) return@LaunchedEffect
        val now = NSDate().timeIntervalSince1970
        if (donationEligible(now, defaults.doubleForKey(FIRST), defaults.integerForKey(OPENS), defaults.doubleForKey(LAST), defaults.boolForKey(DISABLED))) {
            defaults.setDouble(now, forKey = LAST)
            donationPrompt = true
        }
    }
    if (active && idle) {
        updatePrompt?.let { version ->
            AlertDialog(
                onDismissRequest = { updatePrompt = null },
                title = { Text(stringResource(Res.string.masgel_ios_update_found, version)) },
                text = { Text(stringResource(Res.string.masgel_ios_update_description)) },
                confirmButton = { TextButton(onClick = { updatePrompt = null; updates() }) { Text(stringResource(Res.string.masgel_ios_check_update)) } },
                dismissButton = { TextButton(onClick = { updatePrompt = null }) { Text(stringResource(Res.string.masgel_donation_reminder_later)) } },
            )
        }
        if (donationPrompt && updatePrompt == null) {
            AlertDialog(
                onDismissRequest = { donationPrompt = false },
                title = { Text(stringResource(Res.string.masgel_donation_heading)) },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text(stringResource(Res.string.masgel_donation_reminder_message))
                        Text(stringResource(Res.string.masgel_donation_reminder_optional))
                        TextButton(onClick = {
                            defaults.setBool(true, forKey = DISABLED)
                            defaults.removeObjectForKey(FIRST)
                            defaults.removeObjectForKey(OPENS)
                            defaults.removeObjectForKey(LAST)
                            donationPrompt = false
                        }) { Text(stringResource(Res.string.masgel_donation_reminder_never)) }
                    }
                },
                confirmButton = { TextButton(onClick = { donationPrompt = false; donate() }) { Text(stringResource(Res.string.masgel_donation_reminder_now)) } },
                dismissButton = { TextButton(onClick = { donationPrompt = false }) { Text(stringResource(Res.string.masgel_donation_reminder_later)) } },
            )
        }
    }
}
