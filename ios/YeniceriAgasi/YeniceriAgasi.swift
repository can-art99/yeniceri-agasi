import AVFoundation
import CoreHaptics
import SwiftUI
import UIKit
import WebKit

@main
struct YeniceriAgasiApp: App {
    init() {
        // Telefon sessizdeyken oyun da susar, arkada çalan müziği kesmez.
        try? AVAudioSession.sharedInstance().setCategory(.ambient)
    }
    var body: some Scene {
        WindowGroup {
            OyunGorunumu()
                .ignoresSafeArea()
                .statusBarHidden(true)
                .persistentSystemOverlays(.hidden)
                .defersSystemGestures(on: .all)
        }
    }
}

/// Oyun dosyalarını uygulamanın içinden `yeniceri://localhost/` adresiyle sunar.
/// Böylece ses dosyaları ve kayıt, internet olmadan web sürümündeki gibi çalışır.
final class DosyaSunucusu: NSObject, WKURLSchemeHandler {
    private let turler = ["html": "text/html", "js": "text/javascript", "woff2": "font/woff2", "mp3": "audio/mpeg",
                          "m4a": "audio/mp4", "wav": "audio/wav", "png": "image/png"]

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        guard let url = task.request.url, let kok = Bundle.main.resourceURL?.standardizedFileURL else { return }
        let yol = url.path.isEmpty || url.path == "/" ? "index.html" : String(url.path.dropFirst())
        let dosya = kok.appendingPathComponent(yol).standardizedFileURL
        let tur = turler[dosya.pathExtension.lowercased()]
        let veri = tur != nil && dosya.path.hasPrefix(kok.path + "/") ? try? Data(contentsOf: dosya) : nil
        let basliklar = ["Content-Type": tur ?? "text/plain", "Content-Length": String(veri?.count ?? 0), "Cache-Control": "no-store"]
        guard let yanit = HTTPURLResponse(url: url, statusCode: veri == nil ? 404 : 200, httpVersion: "HTTP/1.1", headerFields: basliklar) else { return }
        task.didReceive(yanit)
        task.didReceive(veri ?? Data())
        task.didFinish()
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {}
}

/// Oyunun gönderdiği vuruşları titreşime çevirir. Desenler js/ses.js içindeki titre() ile gelir.
final class Titresim: NSObject, WKScriptMessageHandler {
    private var motor: CHHapticEngine?
    private(set) var sayi = 0

    override init() {
        super.init()
        guard CHHapticEngine.capabilitiesForHardware().supportsHaptics else { return }
        motor = try? CHHapticEngine()
        motor?.playsHapticsOnly = true
        motor?.isAutoShutdownEnabled = true
        motor?.resetHandler = { [weak self] in try? self?.motor?.start() }
    }

    func userContentController(_ denetci: WKUserContentController, didReceive ileti: WKScriptMessage) {
        guard let vuruslar = ileti.body as? [[Double]] else { return }
        sayi += 1
        guard let motor else { return }
        let olaylar = vuruslar.filter { $0.count == 4 }.map { v in
            CHHapticEvent(eventType: v[1] > 0 ? .hapticContinuous : .hapticTransient,
                          parameters: [.init(parameterID: .hapticIntensity, value: Float(v[2])),
                                       .init(parameterID: .hapticSharpness, value: Float(v[3]))],
                          relativeTime: v[0], duration: v[1])
        }
        do {
            try motor.start()
            try motor.makePlayer(with: CHHapticPattern(events: olaylar, parameters: [])).start(atTime: CHHapticTimeImmediate)
        } catch {}
    }
}

struct OyunGorunumu: UIViewRepresentable {
    func makeCoordinator() -> Koordinator { Koordinator() }

    func makeUIView(context: Context) -> WKWebView {
        let ayar = WKWebViewConfiguration()
        ayar.setURLSchemeHandler(DosyaSunucusu(), forURLScheme: "yeniceri")
        ayar.websiteDataStore = .default()
        // Oyunun sesi dokunuş beklemeden açılabilsin.
        ayar.mediaTypesRequiringUserActionForPlayback = []
        ayar.allowsInlineMediaPlayback = true
        ayar.userContentController.add(context.coordinator.titresim, name: "titre")
        #if DEBUG
        ayar.userContentController.addUserScript(WKUserScript(source: "window.hataListesi=[];addEventListener('error',e=>hataListesi.push(String(e.message)));addEventListener('unhandledrejection',e=>hataListesi.push(String(e.reason)))", injectionTime: .atDocumentStart, forMainFrameOnly: true))
        #endif
        // Pencereye takılmadan yüklenen sayfa ekran katsayısını 1 görebiliyor, o zaman oyun bulanık çizilir. Gerçek değer baştan verilir.
        ayar.userContentController.addUserScript(WKUserScript(source: "window.CIHAZ_K=\(UIScreen.main.scale)", injectionTime: .atDocumentStart, forMainFrameOnly: true))
        let web = WKWebView(frame: UIScreen.main.bounds, configuration: ayar)
        web.navigationDelegate = context.coordinator
        web.isOpaque = false
        web.backgroundColor = UIColor(red: 0.231, green: 0.318, blue: 0.439, alpha: 1)
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.scrollView.isScrollEnabled = false
        web.scrollView.bounces = false
        // Klavye açılınca sayfa kaymasın ve küçülmesin, oyun yerinde kalsın.
        web.scrollView.delegate = context.coordinator
        for ad in [UIResponder.keyboardWillShowNotification, UIResponder.keyboardWillHideNotification, UIResponder.keyboardWillChangeFrameNotification, UIResponder.keyboardDidChangeFrameNotification] {
            NotificationCenter.default.removeObserver(web, name: ad, object: nil)
        }
        web.allowsLinkPreview = false
        context.coordinator.web = web
        context.coordinator.ac(web)
        return web
    }

    func updateUIView(_ web: WKWebView, context: Context) {}

    final class Koordinator: NSObject, WKNavigationDelegate, UIScrollViewDelegate {
        func scrollViewDidScroll(_ kaydirma: UIScrollView) {
            if kaydirma.contentOffset != .zero { kaydirma.contentOffset = .zero }
        }

        weak var web: WKWebView?
        let titresim = Titresim()
        private var arkadaydi = false

        override init() {
            super.init()
            let merkez = NotificationCenter.default
            merkez.addObserver(forName: UIApplication.didBecomeActiveNotification, object: nil, queue: .main) { [weak self] _ in self?.sesiUyandir() }
            merkez.addObserver(forName: UIApplication.didEnterBackgroundNotification, object: nil, queue: .main) { [weak self] _ in self?.arkadaydi = true }
            merkez.addObserver(forName: AVAudioSession.mediaServicesWereResetNotification, object: nil, queue: .main) { [weak self] _ in self?.arkadaydi = true; self?.sesiUyandir() }
            merkez.addObserver(forName: AVAudioSession.interruptionNotification, object: nil, queue: .main) { [weak self] not in
                guard let ham = not.userInfo?[AVAudioSessionInterruptionTypeKey] as? UInt,
                      AVAudioSession.InterruptionType(rawValue: ham) == .ended else { return }
                self?.arkadaydi = true
                self?.sesiUyandir()
            }
        }

        // Çentik ve alt çizgi payı oyuna doğrudan verilir, web tarafı bazen geç öğreniyor.
        private func payBildir() {
            guard let web, let pay = web.window?.safeAreaInsets else { return }
            web.evaluateJavaScript("(()=>{const p=document.getElementById('pay');if(p)p.style.padding='\(pay.top)px 0 \(pay.bottom)px';window.CIHAZ_K=\(UIScreen.main.scale)})();0", completionHandler: nil)
        }

        private func sesiUyandir() {
            payBildir()
            let oturum = AVAudioSession.sharedInstance()
            try? oturum.setCategory(.ambient)
            try? oturum.setActive(true)
            // Arka plandan dönünce web tarafındaki ses motoru susabiliyor, o yüzden yeniden kurulur.
            let is_ = arkadaydi ? "yenile" : "uyan"
            web?.evaluateJavaScript("typeof Ses!=='undefined'&&Ses.\(is_)();0", completionHandler: nil)
            #if DEBUG
            if arkadaydi { donusDene() }
            #endif
            arkadaydi = false
        }

        func ac(_ web: WKWebView) {
            guard let url = URL(string: "yeniceri://localhost/index.html") else { return }
            web.load(URLRequest(url: url))
        }

        func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
            payBildir()
            DispatchQueue.main.asyncAfter(deadline: .now() + 1) { [weak self] in self?.payBildir() }
            #if DEBUG
            dene(webView)
            #endif
        }

        #if DEBUG
        // Uygulamadan çıkıp dönünce gerçekten ses çıkıyor mu: davul çalınır, çıkış dalgasının tepesi ölçülür.
        private func donusDene() {
            DispatchQueue.main.asyncAfter(deadline: .now() + 2) { [weak self] in
                let js = "const a=Ses.ac.createAnalyser();Ses.ana.connect(a);const d=new Float32Array(2048);let m=0;const t0=Ses.ac.currentTime;Ses.cal('davul',.6,{i:0});for(let i=0;i<30;i++){await new Promise(r=>setTimeout(r,30));a.getFloatTimeDomainData(d);for(const x of d)m=Math.max(m,Math.abs(x))}return JSON.stringify({durum:Ses.ac.state,saat:Ses.ac.currentTime>t0,sesVar:m>.02,tuval:tv.width})"
                self?.web?.callAsyncJavaScript(js, arguments: [:], in: nil, in: .page) { print("DONUS", $0); fflush(stdout) }
            }
        }

        // Simülatör denemesi: SAHNE ortam değişkenindeki ekranı açar; kayıt, ses, yazı tipi ve hataları derleme kaydına yazar.
        private func dene(_ webView: WKWebView) {
            let ekran = ProcessInfo.processInfo.environment["SAHNE"] ?? "giris"
            DispatchQueue.main.asyncAfter(deadline: .now() + 4) {
                let vary = ProcessInfo.processInfo.environment["VARYANT"] ?? ""
                if !vary.isEmpty {
                    let deney = """
                    const b=document.body.style,v=vary;
                    if(v!=='A'){document.documentElement.style.cssText='position:fixed;inset:0;width:100%';b.position='fixed';b.inset='0';b.width='100%';const s=document.createElement('style');s.textContent='#o{position:absolute!important}';document.head.append(s)}
                    if(v==='C'){document.getElementById('ad').remove()}
                    if(v==='D'){document.querySelector('meta[name=viewport]').content='width=1206,initial-scale=0.333333,minimum-scale=0.333333,maximum-scale=0.333333,viewport-fit=cover,user-scalable=no'}
                    if(v==='E'){tv.style.willChange='transform'}
                    await new Promise(r=>setTimeout(r,1500));boyutla();await new Promise(r=>setTimeout(r,2500));const q=tv.getBoundingClientRect();
                    return JSON.stringify({v,dpr:devicePixelRatio,en:innerWidth,tuval:tv.width,kutu:[q.x,q.y,q.width,q.height],vv:visualViewport.scale})
                    """
                    webView.callAsyncJavaScript(deney, arguments: ["vary": vary], in: nil, in: .page) { print("DENEY", $0); fflush(stdout) }
                    return
                }
                let js = """
                const once=localStorage.getItem('deneme');localStorage.setItem('deneme','1');Ses.uyan();
                if(ekran!=='giris'){D={...YENI(),giris:true,gun:3,rutbe:3,cm:5,nam:130,bilek:9,akce:60,kiv:.5,k:{...KIM0,ad:'Yusuf',miz:2}};
                 if(ekran==='kisla')git(Avlu);else if(ekran==='talim'){Avlu.tab=1;git(Avlu)}else if(ekran==='hunkar'){Avlu.tab=2;git(Avlu)}else if(ekran==='yarat')git(Yarat);else if(ekran==='berber')git(Berber);else if(ekran==='ocak')git(OcakBasi);
                 else if(ekran==='ayarlar'){git(Avlu);ayar()}else if(ekran==='olay'){D.olay='sefer';git(Avlu)}else git(OYUN[ekran],1)}
                await new Promise(r=>setTimeout(r,3000));kaydet();titre(30);
                let kare=0;const t0=performance.now();await new Promise(r=>{const f=()=>{kare++;performance.now()-t0<3000?requestAnimationFrame(f):r()};f()});
                return JSON.stringify({ekran,dpr:devicePixelRatio,cihazK:window.CIHAZ_K,tuval:tv.width,en:innerWidth,boy:innerHeight,H,ust:Math.round(sT),alt:Math.round(sB),kareSn:Math.round(kare/3),yaziTipi:document.fonts.check('60px Rakkas')&&document.fonts.check('700 40px AlegreyaS'),ses:Ses.ac?Ses.ac.state:'yok',kayitSes:Object.keys(Ses.b).length,kayit:(localStorage.getItem(KAYITADI)||'').length,oncekiAcilis:once,hatalar:window.hataListesi});
                """
                webView.callAsyncJavaScript(js, arguments: ["ekran": ekran], in: nil, in: .page) { [weak self] sonuc in
                    switch sonuc {
                    case .success(let v): print("DENEME", v, "titresim", self?.titresim.sayi ?? -1)
                    case .failure(let e): print("DENEME HATA", e)
                    }
                    fflush(stdout)
                }
            }
        }
        #endif

        // iOS belleği boşaltırsa oyun yeniden açılır, kayıt yerinde durur.
        func webViewWebContentProcessDidTerminate(_ webView: WKWebView) { ac(webView) }

        func webView(_ webView: WKWebView, decidePolicyFor navigationAction: WKNavigationAction,
                     decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            decisionHandler(navigationAction.request.url?.scheme == "yeniceri" ? .allow : .cancel)
        }
    }
}
