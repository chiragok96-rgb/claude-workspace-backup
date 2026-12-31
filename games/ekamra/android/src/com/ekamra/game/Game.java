package com.ekamra.game;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

/** Shows the game full screen. Every file comes from the app itself, so it plays without internet. */
public class Game extends Activity {
    private static final String HOST = "ekamra.game";
    private static final Map<String, String> TYPE = new HashMap<String, String>();
    static {
        TYPE.put("html", "text/html"); TYPE.put("js", "text/javascript"); TYPE.put("css", "text/css"); TYPE.put("json", "application/json");
        TYPE.put("webp", "image/webp"); TYPE.put("png", "image/png"); TYPE.put("mp3", "audio/mpeg"); TYPE.put("woff2", "font/woff2");
    }
    private WebView web;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        try { // draw behind the camera cut-out (Android 9 and later)
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.getClass().getField("layoutInDisplayCutoutMode").setInt(p, 1);
            getWindow().setAttributes(p);
        } catch (Exception e) { /* older phone */ }
        web = new WebView(this);
        web.setBackgroundColor(0xff2b070c);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setHapticFeedbackEnabled(false);
        web.setLongClickable(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false); s.setAllowContentAccess(false); s.setSupportZoom(false); s.setTextZoom(100);
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                if (!HOST.equals(r.getUrl().getHost())) return none();
                String path = r.getUrl().getPath();
                path = path == null || path.length() < 2 ? "index.html" : path.substring(1);
                String t = TYPE.get(path.substring(path.lastIndexOf('.') + 1));
                try {
                    InputStream in = getAssets().open("web/" + path);
                    Map<String, String> h = new HashMap<String, String>();
                    h.put("Cache-Control", "no-store");
                    boolean text = t != null && (t.startsWith("text/") || t.endsWith("json"));
                    return new WebResourceResponse(t == null ? "application/octet-stream" : t, text ? "utf-8" : null, 200, "OK", h, in);
                } catch (IOException e) { return none(); }
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v, String url) { return true; }
        });
        setContentView(web, new ViewGroup.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        web.loadUrl("https://" + HOST + "/index.html");
    }
    private static WebResourceResponse none() { return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new java.io.ByteArrayInputStream(new byte[0])); }

    @Override public void onWindowFocusChanged(boolean on) {
        super.onWindowFocusChanged(on);
        if (on) getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);
    }
    @Override public void onBackPressed() { web.evaluateJavascript("window.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true}));window.dispatchEvent(new KeyboardEvent('keyup',{code:'Escape'}))", null); }
    @Override protected void onPause() { web.onPause(); super.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
}
