package dev.peanuts;

import android.content.Context;
import dev.nxnative.android.BuildConfig;
import dev.peanuts.settings.CompanionSection;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;

public final class SkywardThor {
    public static final String TITLE = "01002DA013484000";
    public static final String PACKAGE = "SkywardSwordHD";
    public static final String VERSION = "1.0.1";
    private static final String FILE = TITLE + "-" + PACKAGE + "-" + VERSION + ".dsmod.zip";

    private SkywardThor() {}

    public static boolean includes(String title) {
        return BuildConfig.APPLICATION_ID.equals("dev.nxnative.android.skywardthor") && TITLE.equalsIgnoreCase(title);
    }

    public static void install(Context context, File root) throws IOException {
        String active = CompanionSection.packageFor(root, TITLE);
        if (active != null) {
            String version = Installer.installedVersion(root, active);
            if (version != null && Catalog.compareVersions(version, VERSION) >= 0) return;
        }
        File temp = File.createTempFile("skyward-", ".zip", context.getCacheDir());
        try (InputStream in = context.getAssets().open(FILE)) {
            CompanionFile.copy(in, temp, 2L << 20);
            Installer.installFile(temp, CompanionFile.read(temp, FILE), root, TITLE, "Skyward Sword HD", false, context, null);
        } finally {
            temp.delete();
        }
    }
}
