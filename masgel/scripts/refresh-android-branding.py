#!/usr/bin/env python3
"""Apply MasGel Android identity and visual refresh while preserving upstream notices."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / "androidApp/src/main/kotlin/com/metrolist/android"
S = ROOT / "shared/src/commonMain/kotlin/com/metrolist/shared"
R = ROOT / "shared/src/commonMain/composeResources"
changed = set()

def replace(p, old, new):
    s = p.read_text(encoding="utf-8")
    if new in s and old not in s:
        return
    if s.count(old) != 1:
        raise RuntimeError(f"Unexpected anchor ({s.count(old)}): {p.relative_to(ROOT)}: {old[:100]}")
    p.write_text(s.replace(old, new, 1), encoding="utf-8")
    changed.add(p)

def add_imports(p, imports):
    s = p.read_text(encoding="utf-8")
    new = [i for i in imports if f"import {i}\n" not in s]
    if not new:
        return
    at = s.index("\nimport ") + 1
    p.write_text(s[:at] + "".join(f"import {i}\n" for i in new) + s[at:], encoding="utf-8")
    changed.add(p)

# Share only the actual running MasGel package, not any upstream release. Preserve old
# temporary-file cleanup, but use the new name for every newly shared APK.
p = A / "ui/screens/settings/UpdatesScreen.kt"
replace(p, '            check(sourceApk.isFile) { "Installed APK is unavailable" }', '''            check(sourceApk.isFile) { "Installed APK is unavailable" }
            check(context.packageName == "com.bogelproject.music" ||
                context.packageName.startsWith("com.bogelproject.music.")) { "Unexpected application ID" }
            check(context.applicationInfo.splitSourceDirs.isNullOrEmpty()) { "Split APK cannot be shared as a standalone APK" }
            val archiveInfo = context.packageManager.getPackageArchiveInfo(sourceApk.absolutePath, 0)
            check(archiveInfo?.packageName == context.packageName) { "APK identity mismatch" }''')
replace(p, '?.filter { it.name.startsWith("metrolist-") && now - it.lastModified() > APK_SHARE_CACHE_MAX_AGE_MS }', '''?.filter {
                    (it.name.startsWith("metrolist-") || it.name.startsWith("MasGel-Music-")) &&
                        now - it.lastModified() > APK_SHARE_CACHE_MAX_AGE_MS
                }''')
replace(p, 'val destination = File.createTempFile("metrolist-", ".apk", directory)', '''val version = AppUpdateManager.currentVersion.replace(Regex("[^A-Za-z0-9._-]"), "_")
            val destination = File.createTempFile("MasGel-Music-$version-", ".apk", directory)''')
replace(p, '            putExtra(Intent.EXTRA_STREAM, apkUri)', '''            putExtra(Intent.EXTRA_SUBJECT, "MasGel Music")
            putExtra(Intent.EXTRA_STREAM, apkUri)''')

# About: the PNG already contains an opaque purple tile and white mark. Tinting it
# made the mark disappear. Use the full-color image without applying a color filter.
p = S / "ui/screens/AboutScreen.kt"
replace(p, '''                    colorFilter = ColorFilter.tint(colorScheme.onPrimaryContainer, BlendMode.SrcIn),
                    modifier = Modifier.padding(12.dp),''', '''                    modifier = Modifier.fillMaxSize(),''')
replace(p, '''                color = colorScheme.primaryContainer,
                modifier = Modifier.size(112.dp),''', '''                color = Color(0xFF8B5CF6),
                modifier = Modifier.size(112.dp),''')
replace(p, '''                    .logoStripes(logo, colorScheme.primary.copy(alpha = 0.08f))
                    .padding(horizontal = 24.dp, vertical = 28.dp),''', '''                    .padding(horizontal = 24.dp, vertical = 32.dp),''')
replace(p, 'text = "Maintained by MasGel Project",', 'text = stringResource(Res.string.masgel_maintainer),')
replace(p, 'text = if (showOpenSourceCredits) "Hide open-source credits" else "Open-source credits",', '''text = stringResource(if (showOpenSourceCredits) Res.string.masgel_hide_credits else Res.string.masgel_open_source_credits),''')
add_imports(p, ["com.metrolist.shared.generated.resources.masgel_maintainer","com.metrolist.shared.generated.resources.masgel_hide_credits","com.metrolist.shared.generated.resources.masgel_open_source_credits"])

# Android home hero: actual layout addition, not just a different theme seed.
p = A / "ui/screens/HomeScreen.kt"
add_imports(p, ["androidx.compose.foundation.Image","androidx.compose.foundation.background","androidx.compose.foundation.layout.Row","androidx.compose.foundation.layout.fillMaxWidth","androidx.compose.foundation.layout.size","androidx.compose.material3.Surface","androidx.compose.ui.graphics.Brush","androidx.compose.ui.graphics.Color","androidx.compose.ui.text.font.FontWeight","com.metrolist.shared.generated.resources.app_name","com.metrolist.shared.generated.resources.logo","com.metrolist.shared.generated.resources.masgel_home_tagline","org.jetbrains.compose.resources.painterResource"])
replace(p, '''            header = { horizontalShelves ->
                if (isTv) {''', '''            header = { horizontalShelves ->
                if (!isTv) {
                    item(key = "masgel_brand_hero") {
                        Surface(
                            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 10.dp),
                            shape = RoundedCornerShape(22.dp),
                            color = Color(0xFF241044),
                        ) {
                            Row(
                                modifier = Modifier.fillMaxWidth()
                                    .background(Brush.horizontalGradient(listOf(Color(0xFF241044), Color(0xFF6639B5))))
                                    .padding(18.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(14.dp),
                            ) {
                                Image(
                                    painter = painterResource(Res.drawable.logo),
                                    contentDescription = null,
                                    modifier = Modifier.size(60.dp),
                                )
                                Column(modifier = Modifier.weight(1f)) {
                                    Text(
                                        text = stringResource(Res.string.app_name),
                                        style = MaterialTheme.typography.headlineSmall,
                                        color = Color.White,
                                        fontWeight = FontWeight.Bold,
                                    )
                                    Text(
                                        text = stringResource(Res.string.masgel_home_tagline),
                                        style = MaterialTheme.typography.bodyMedium,
                                        color = Color(0xFFE9DDFF),
                                    )
                                }
                            }
                        }
                    }
                }
                if (isTv) {''')
# RowScope.weight is a scoped member extension; existing Row content supplies its receiver.
p = A / "ui/MetrolistApp.kt"
add_imports(p, ["com.metrolist.shared.generated.resources.app_name"])
replace(p, '''                                                                Screen.Home -> {
                                                                    stringResource(Res.string.home)
                                                                }''', '''                                                                Screen.Home -> {
                                                                    stringResource(Res.string.app_name)
                                                                }''')
replace(p, '        SupportPrompt()\n', '        // No upstream promotional donation prompt in the MasGel Android distribution.\n')
# Keep attribution in About/credits. Do not remove contributors or copyright notices.
p = S / "ui/mobile/MobileApp.kt"
replace(p, '            SupportPrompt()\n', '            // No upstream promotional donation prompt in the MasGel distribution.\n')

# New defaults: floating navigation, modern compact player, gradient player backdrop,
# rounded play button; saved preferences remain intact.
p = S / "settings/Settings.kt"
for old, new in [
    ("var floatingNavBar by preference(FloatingNavBarKey, false)", "var floatingNavBar by preference(FloatingNavBarKey, true)"),
    ("var floatingTopBar by preference(FloatingTopBarKey, false)", "var floatingTopBar by preference(FloatingTopBarKey, true)"),
    ("var miniPlayerType by preference(MiniPlayerType.EXPRESSIVE)", "var miniPlayerType by preference(MiniPlayerType.MODERN)"),
    ("var playerBackgroundStyle by preference(PlayerBackgroundStyle.SOLID)", "var playerBackgroundStyle by preference(PlayerBackgroundStyle.GRADIENT)"),
    ("var useRoundedRectPlayButton by preference(false)", "var useRoundedRectPlayButton by preference(true)"),
    ("var sliderTrackThicknessDp by preference(SliderTrackThicknessDpKey, 5f)", "var sliderTrackThicknessDp by preference(SliderTrackThicknessDpKey, 4f)"),
]:
    replace(p, old, new)
p = S / "ui/theme/Shapes.kt"
replace(p, '''        extraSmall = RoundedCornerShape(16.dp),
        small = RoundedCornerShape(20.dp),
        medium = RoundedCornerShape(24.dp),
        large = RoundedCornerShape(28.dp),
        extraLarge = RoundedCornerShape(32.dp),''', '''        extraSmall = RoundedCornerShape(6.dp),
        small = RoundedCornerShape(12.dp),
        medium = RoundedCornerShape(18.dp),
        large = RoundedCornerShape(22.dp),
        extraLarge = RoundedCornerShape(28.dp),''')
replace(p, 'val CardShape = RoundedCornerShape(20.dp)', 'val CardShape = RoundedCornerShape(16.dp)')
replace(p, 'val EnhancedAlbumArtShape = RoundedCornerShape(32.dp)', 'val EnhancedAlbumArtShape = RoundedCornerShape(20.dp)')
p = S / "ui/settings/SharedSettingsScreen.kt"
replace(p, 'shape = connectedShape(first, last, outer = 20.dp, inner = 5.dp),', 'shape = connectedShape(first, last, outer = 14.dp, inner = 8.dp),')

# Visible output filenames (not database keys or protocol IDs).
p = A / "backup/AutomaticBackupWorker.kt"
replace(p, 'BACKUP_FILENAME_PREFIX = "metrolist-backup"', 'BACKUP_FILENAME_PREFIX = "MasGel-Music-backup"')
p = A / "backup/BackupRestoreManager.kt"
replace(p, 'error("Backup does not contain Metrolist data")', 'error("Backup does not contain compatible music library data")')
p = A / "ui/screens/CrashActivity.kt"
replace(p, 'val fileName = "metrolist_crash_$timestamp.txt"', 'val fileName = "masgel_music_crash_$timestamp.txt"')
p = A / "ui/screens/settings/PlaybackEventLogSection.kt"
replace(p, 'File.createTempFile("metrolist-playback-$timestamp-", ".txt", dir)', 'File.createTempFile("masgel-music-playback-$timestamp-", ".txt", dir)')
p = S / "youtube/playback/PlaybackEventLog.kt"
replace(p, 'appendLine("Metrolist application event log")', 'appendLine("MasGel Music application event log")')

# Replace only visible string values, never resource names, translation attribution,
# upstream creator credit, paths or descriptions explicitly referring to legacy data.
keep = {"credits_creator", "credits_creator_section", "matugen_colors_description",
        "onboarding_migration_title", "onboarding_migration_description",
        "classic_recommendations_desc", "classic_recommendations_desc_desktop"}
pattern = re.compile(r'(<string\b[^>]*\bname="([^"]+)"[^>]*>)(.*?)(</string>)', re.S)
extra = {
    "values": {
        "masgel_home_tagline": "Your music, your vibes.",
        "masgel_maintainer": "Maintained by MasGel Project",
        "masgel_open_source_credits": "Open-source credits",
        "masgel_hide_credits": "Hide open-source credits",
    },
    "values-in": {
        "masgel_home_tagline": "Musikmu, suasanamu.",
        "masgel_maintainer": "Dikelola oleh MasGel Project",
        "masgel_open_source_credits": "Kredit sumber terbuka",
        "masgel_hide_credits": "Sembunyikan kredit sumber terbuka",
    },
}
count = 0
for p in sorted(R.glob("values*/strings.xml")):
    s = p.read_text(encoding="utf-8")
    def edit(m):
        global count
        opening, key, value, closing = m.groups()
        if key in keep:
            return m.group(0)
        if key == "account_menu_license":
            revised = "GPL-3.0 · Open source"
        else:
            revised = re.sub(r"Metrolist", "MasGel Music", value, flags=re.I)
        if revised != value:
            count += 1
        return opening + revised + closing
    n = pattern.sub(edit, s)
    for key, value in extra.get(p.parent.name, {}).items():
        if f'name="{key}"' not in n:
            if n.count("</resources>") != 1:
                raise RuntimeError(f"Unexpected XML root: {p}")
            n = n.replace("</resources>", f'    <string name="{key}">{value}</string>\n</resources>', 1)
    if n != s:
        ET.fromstring(n)
        p.write_text(n, encoding="utf-8")
        changed.add(p)

# Check that no ordinary visible resource still refers to the previous brand.
for p in R.glob("values*/strings.xml"):
    for m in pattern.finditer(p.read_text(encoding="utf-8")):
        if m.group(2) not in keep and re.search("Metrolist", m.group(3), re.I):
            raise RuntimeError(f"Residual visible brand: {p}:{m.group(2)}")
print(f"Updated {len(changed)} files; replaced {count} visible string values.")
for p in sorted(changed):
    print(p.relative_to(ROOT))
