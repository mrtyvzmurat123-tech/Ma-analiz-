<!DOCTYPE html>
<html lang="tr" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Maç Analiz & Tahmin Asistanı</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Font Awesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <!-- Google Fonts: Inter -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                    },
                    colors: {
                        slate: {
                            850: '#151e32',
                            900: '#0f172a',
                            950: '#090d16',
                        },
                        emerald: {
                            450: '#10b981',
                        }
                    },
                    animation: {
                        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
                        'fade-in': 'fadeIn 0.4s ease-out forwards',
                    },
                    keyframes: {
                        fadeIn: {
                            '0%': { opacity: '0', transform: 'translateY(10px)' },
                            '100%': { opacity: '1', transform: 'translateY(0)' },
                        }
                    }
                }
            }
        }
    </script>
    <style>
        /* Özel Kaydırma Çubuğu */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0f172a;
        }
        ::-webkit-scrollbar-thumb {
            background: #334155;
            border-radius: 3px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #475569;
        }
        
        /* Glassmorphism ve İnce Efektler */
        .glass-card {
            background: rgba(30, 41, 59, 0.7);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
        }
        
        .drop-zone-active {
            border-color: #10b981 !important;
            background-color: rgba(16, 185, 129, 0.08) !important;
        }
    </style>
</head>
<body class="bg-slate-950 text-slate-100 font-sans min-h-screen flex flex-col selection:bg-emerald-500 selection:text-white overflow-x-hidden">

    <!-- Bildirim Mesaj Kutusu (Alert yerine kullanılır) -->
    <div id="toast-container" class="fixed top-5 right-5 z-50 flex flex-col gap-2 max-w-sm w-full pointer-events-none"></div>

    <!-- Üst Navigasyon Barı -->
    <header class="sticky top-0 z-30 bg-slate-900/90 backdrop-blur-md border-b border-slate-800 px-4 sm:px-6 py-3.5">
        <div class="max-w-7xl mx-auto flex items-center justify-between">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center shadow-lg shadow-emerald-500/20">
                    <i class="fa-solid fa-chart-line text-white text-lg"></i>
                </div>
                <div>
                    <h1 class="text-lg sm:text-xl font-bold tracking-tight text-white flex items-center gap-2">
                        AI Maç Analiz <span class="text-xs font-semibold px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">PRO</span>
                    </h1>
                    <p class="text-xs text-slate-400 hidden sm:block">Görsel Veri Okuma & İstatistiksel Tahmin Motoru</p>
                </div>
            </div>

            <div class="flex items-center gap-2 sm:gap-3">
                <button onclick="resetForm()" class="px-3 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs sm:text-sm font-medium transition flex items-center gap-2 border border-slate-700">
                    <i class="fa-solid fa-rotate-right"></i>
                    <span class="hidden sm:inline">Yeni Analiz</span>
                </button>
                <button onclick="toggleHistoryDrawer()" class="relative px-3.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-white text-xs sm:text-sm font-medium transition flex items-center gap-2 border border-slate-700">
                    <i class="fa-solid fa-clock-rotate-left text-emerald-400"></i>
                    <span>Geçmiş</span>
                    <span id="history-badge" class="hidden ml-1 px-1.5 py-0.2 text-[10px] font-bold bg-emerald-500 text-slate-950 rounded-full">0</span>
                </button>
            </div>
        </div>
    </header>

    <!-- Ana İçerik Alanı -->
    <main class="flex-grow max-w-7xl w-full mx-auto px-4 sm:px-6 py-6 sm:py-8">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 sm:gap-8 items-start">
            
            <!-- SOL KOLON: Görsel Yükleme ve Bağlam Girişi (5 birim) -->
            <div class="lg:col-span-5 flex flex-col gap-6">
                
                <!-- Görsel Yükleme Kartı -->
                <div class="glass-card rounded-2xl p-5 sm:p-6 shadow-xl">
                    <div class="flex items-center justify-between mb-4">
                        <h2 class="text-base font-semibold text-white flex items-center gap-2">
                            <i class="fa-solid fa-images text-emerald-400"></i>
                            1. Analiz Görsellerini Yükle
                        </h2>
                        <span class="text-xs text-slate-400 bg-slate-800 px-2.5 py-1 rounded-lg border border-slate-700">
                            <kbd class="font-mono text-emerald-400">Ctrl+V</kbd> Yapıştır
                        </span>
                    </div>

                    <!-- Sürükle Bırak & Seçim Alanı -->
                    <div id="drop-zone" class="border-2 border-dashed border-slate-700 hover:border-emerald-500/70 rounded-xl p-6 text-center cursor-pointer transition-all duration-200 bg-slate-900/50 group">
                        <input type="file" id="file-input" class="hidden" accept="image/*" multiple>
                        <div class="w-12 h-12 rounded-full bg-slate-800 group-hover:bg-emerald-500/20 text-slate-400 group-hover:text-emerald-400 flex items-center justify-center mx-auto mb-3 transition-colors">
                            <i class="fa-solid fa-cloud-arrow-up text-xl"></i>
                        </div>
                        <p class="text-sm font-medium text-slate-200 mb-1">
                            Ekran görüntülerini buraya sürükleyin veya <span class="text-emerald-400 underline">seçin</span>
                        </p>
                        <p class="text-xs text-slate-400">
                            Maç istatistikleri, form grafiği, H2H, xG veya oran ekran görüntüleri (Max 5 görsel)
                        </p>
                    </div>

                    <!-- Yüklenen Görseller Önizleme Grid'i -->
                    <div id="image-preview-container" class="hidden mt-4">
                        <div class="flex items-center justify-between text-xs text-slate-400 mb-2">
                            <span id="image-count-text">0 görsel eklendi</span>
                            <button onclick="clearAllImages()" class="text-rose-400 hover:text-rose-300 transition">Tümünü Temizle</button>
                        </div>
                        <div id="image-preview-grid" class="grid grid-cols-2 sm:grid-cols-3 gap-3">
                            <!-- Önizleme öğeleri buraya JS ile eklenecek -->
                        </div>
                    </div>
                </div>

                <!-- Ek Notlar & Bağlam Kartı -->
                <div class="glass-card rounded-2xl p-5 sm:p-6 shadow-xl">
                    <h2 class="text-base font-semibold text-white flex items-center gap-2 mb-3">
                        <i class="fa-solid fa-pen-to-square text-emerald-400"></i>
                        2. Ek Maç Bağlamı & Notlar <span class="text-xs font-normal text-slate-400">(İsteğe Bağlı)</span>
                    </h2>
                    <textarea id="match-context" rows="3" placeholder="Örn: Ev sahibinde as kaleci ve golcü sakat. Hava yağmurlu. Deplasman takımı hafta içi Avrupa maçından yorgun dönüyor..." class="w-full rounded-xl bg-slate-900/80 border border-slate-700 focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 text-sm text-slate-200 placeholder-slate-500 p-3.5 transition outline-none resize-none"></textarea>
                    
                    <!-- Hızlı Etiketler -->
                    <div class="flex flex-wrap gap-1.5 mt-3">
                        <button type="button" onclick="appendContext('Ev sahibinde önemli eksikler var. ')" class="text-[11px] px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition">+ Eksik Oyuncu</button>
                        <button type="button" onclick="appendContext('Derbi / Yüksek tansiyonlu maç. ')" class="text-[11px] px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition">+ Derbi Atmosferi</button>
                        <button type="button" onclick="appendContext('Kupa rövanş maçı, ilk maç avantajı var. ')" class="text-[11px] px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition">+ Rövanş Maçı</button>
                    </div>
                </div>

                <!-- Analiz Başlat Butonu -->
                <button id="analyze-btn" onclick="startAnalysis()" class="w-full py-4 px-6 rounded-2xl bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 text-slate-950 font-bold text-base shadow-lg shadow-emerald-500/25 transition-all duration-200 flex items-center justify-center gap-3 disabled:opacity-50 disabled:cursor-not-allowed transform active:scale-[0.99]">
                    <i class="fa-solid fa-wand-magic-sparkles text-lg"></i>
                    <span>Yapay Zeka ile Analiz Et</span>
                </button>

            </div>

            <!-- SAĞ KOLON: Analiz Sonuç Paneli (7 birim) -->
            <div class="lg:col-span-7">
                
                <!-- Başlangıç Boş Durum Ekranı -->
                <div id="empty-state" class="glass-card rounded-2xl p-8 sm:p-12 text-center border border-slate-800/80 min-h-[460px] flex flex-col items-center justify-center">
                    <div class="w-20 h-20 rounded-2xl bg-slate-900 border border-slate-800 flex items-center justify-center mb-5 shadow-inner">
                        <i class="fa-solid fa-futbol text-3xl text-emerald-500/70"></i>
                    </div>
                    <h3 class="text-xl font-bold text-white mb-2">Analiz Bekleniyor</h3>
                    <p class="text-sm text-slate-400 max-w-md mb-6 leading-relaxed">
                        Sofascore, Mackolik, Flashscore veya bahis sitelerinden aldığınız istatistik ve oran ekran görüntülerini sol panele yükleyin veya <kbd class="px-1.5 py-0.5 bg-slate-800 rounded text-slate-300 text-xs">Ctrl+V</kbd> ile yapıştırın.
                    </p>
                    <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 w-full max-w-lg text-left">
                        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800/80">
                            <i class="fa-solid fa-eye text-emerald-400 mb-1.5"></i>
                            <div class="text-xs font-semibold text-slate-200">OCR & Veri Okuma</div>
                            <div class="text-[11px] text-slate-400">Görseldeki tüm oran ve istatistikleri çıkarır.</div>
                        </div>
                        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800/80">
                            <i class="fa-solid fa-scale-balanced text-blue-400 mb-1.5"></i>
                            <div class="text-xs font-semibold text-slate-200">Form & Momentum</div>
                            <div class="text-[11px] text-slate-400">Takımların xG ve son maç güçlerini kıyaslar.</div>
                        </div>
                        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800/80">
                            <i class="fa-solid fa-bullseye text-amber-400 mb-1.5"></i>
                            <div class="text-xs font-semibold text-slate-200">Olasılık & Skor</div>
                            <div class="text-[11px] text-slate-400">1-X-2, Alt/Üst ve kesin skor tahmini sunar.</div>
                        </div>
                    </div>
                </div>

                <!-- Yükleniyor (Loading) Animasyonu -->
                <div id="loading-state" class="hidden glass-card rounded-2xl p-8 sm:p-12 text-center min-h-[460px] flex flex-col items-center justify-center">
                    <div class="relative w-20 h-20 mb-6">
                        <div class="absolute inset-0 rounded-full border-4 border-slate-800"></div>
                        <div class="absolute inset-0 rounded-full border-4 border-emerald-500 border-t-transparent animate-spin"></div>
                        <div class="absolute inset-0 flex items-center justify-center">
                            <i class="fa-solid fa-microchip text-emerald-400 text-2xl animate-pulse"></i>
                        </div>
                    </div>
                    <h3 class="text-lg font-bold text-white mb-2" id="loading-title">Görseller Taranıyor ve Veriler İşleniyor...</h3>
                    <p class="text-sm text-slate-400 max-w-md" id="loading-subtitle">
                        Yapay zeka ekran görüntülerindeki takım formlarını, gol beklentilerini (xG) ve oran hareketlerini analiz ediyor.
                    </p>
                </div>

                <!-- Analiz Sonuç Raporu -->
                <div id="result-container" class="hidden flex flex-col gap-5 animate-fade-in">
                    
                    <!-- Rapor Üst Başlık ve Risk Rozeti -->
                    <div class="glass-card rounded-2xl p-5 sm:p-6 border-l-4 border-l-emerald-500">
                        <div class="flex flex-wrap items-start justify-between gap-4">
                            <div>
                                <div class="flex items-center gap-2 text-xs text-emerald-400 font-semibold uppercase tracking-wider mb-1">
                                    <i class="fa-solid fa-trophy"></i>
                                    <span id="res-league">Lig / Turnuva Bilgisi</span>
                                </div>
                                <h2 id="res-match-title" class="text-xl sm:text-2xl font-extrabold text-white tracking-tight">
                                    Ev Sahibi vs Deplasman
                                </h2>
                            </div>
                            <div class="flex items-center gap-2">
                                <span id="res-risk-badge" class="px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 border">
                                    <i class="fa-solid fa-shield-halved"></i>
                                    <span>Orta Risk</span>
                                </span>
                                <button onclick="copyReportToClipboard()" title="Raporu Kopyala" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition">
                                    <i class="fa-regular fa-copy"></i>
                                </button>
                            </div>
                        </div>

                        <!-- Ana Tahmin Özeti Kutusu -->
                        <div class="mt-5 p-4 rounded-xl bg-gradient-to-r from-emerald-500/15 via-teal-500/10 to-slate-900/50 border border-emerald-500/30 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                            <div>
                                <span class="text-[11px] font-semibold uppercase tracking-wider text-emerald-400 block mb-0.5">Birincil Yapay Zeka Tahmini</span>
                                <div id="res-primary-pick" class="text-lg sm:text-xl font-bold text-white">MS 1 & 1.5 Üst</div>
                            </div>
                            <div class="flex items-center gap-3 bg-slate-950/60 px-4 py-2.5 rounded-xl border border-slate-800">
                                <div class="text-right">
                                    <span class="text-[10px] text-slate-400 block uppercase">Skor Tahmini</span>
                                    <span id="res-correct-score" class="text-lg font-extrabold text-emerald-400 font-mono">2 - 1</span>
                                </div>
                                <div class="h-8 w-[1px] bg-slate-800"></div>
                                <div>
                                    <span class="text-[10px] text-slate-400 block uppercase">Güven Skoru</span>
                                    <span id="res-confidence" class="text-lg font-extrabold text-white font-mono">%74</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- 1 - X - 2 Olasılık Barları -->
                    <div class="glass-card rounded-2xl p-5 sm:p-6">
                        <h3 class="text-sm font-bold text-slate-200 uppercase tracking-wider mb-4 flex items-center gap-2">
                            <i class="fa-solid fa-chart-pie text-emerald-400"></i>
                            Maç Sonucu Olasılık Dağılımı (1 - X - 2)
                        </h3>
                        
                        <!-- Görsel Yüzde Barı -->
                        <div class="w-full h-4 rounded-full bg-slate-800 overflow-hidden flex mb-4 p-0.5 gap-0.5">
                            <div id="bar-home" style="width: 45%" class="bg-emerald-500 h-full rounded-l-full transition-all duration-700"></div>
                            <div id="bar-draw" style="width: 28%" class="bg-amber-500 h-full transition-all duration-700"></div>
                            <div id="bar-away" style="width: 27%" class="bg-blue-500 h-full rounded-r-full transition-all duration-700"></div>
                        </div>

                        <!-- Sayısal Değerler -->
                        <div class="grid grid-cols-3 gap-3 text-center">
                            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
                                <div class="text-xs text-slate-400 mb-1 truncate" id="label-home">Ev Sahibi (1)</div>
                                <div id="prob-home" class="text-lg sm:text-xl font-extrabold text-emerald-400">%45</div>
                            </div>
                            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
                                <div class="text-xs text-slate-400 mb-1">Beraberlik (X)</div>
                                <div id="prob-draw" class="text-lg sm:text-xl font-extrabold text-amber-400">%28</div>
                            </div>
                            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
                                <div class="text-xs text-slate-400 mb-1 truncate" id="label-away">Deplasman (2)</div>
                                <div id="prob-away" class="text-lg sm:text-xl font-extrabold text-blue-400">%27</div>
                            </div>
                        </div>
                    </div>

                    <!-- Gol & Özel Market Tahminleri (Alt/Üst & KG Var/Yok) -->
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                        <div class="glass-card rounded-2xl p-5">
                            <div class="flex items-center justify-between mb-2">
                                <span class="text-xs font-bold text-slate-400 uppercase">2.5 Gol Alt / Üst</span>
                                <i class="fa-solid fa-futbol text-emerald-400"></i>
                            </div>
                            <div id="res-over-under" class="text-lg font-bold text-white mb-1">2.5 ÜST (%68)</div>
                            <p id="res-over-under-note" class="text-xs text-slate-400 leading-relaxed">İki takımın son 5 maçlık gol ortalaması 3.1 seviyesinde.</p>
                        </div>

                        <div class="glass-card rounded-2xl p-5">
                            <div class="flex items-center justify-between mb-2">
                                <span class="text-xs font-bold text-slate-400 uppercase">Karşılıklı Gol (KG)</span>
                                <i class="fa-solid fa-arrows-left-right text-blue-400"></i>
                            </div>
                            <div id="res-btts" class="text-lg font-bold text-white mb-1">KG VAR (%64)</div>
                            <p id="res-btts-note" class="text-xs text-slate-400 leading-relaxed">Deplasman ekibi son 6 dış saha maçının 5'inde skor üretti.</p>
                        </div>
                    </div>

                    <!-- Form & Momentum Karşılaştırması -->
                    <div class="glass-card rounded-2xl p-5 sm:p-6">
                        <h3 class="text-sm font-bold text-slate-200 uppercase tracking-wider mb-3 flex items-center gap-2">
                            <i class="fa-solid fa-bolt text-amber-400"></i>
                            Takım Formu & Momentum Kıyaslaması
                        </h3>
                        <p id="res-form-comparison" class="text-sm text-slate-300 leading-relaxed">
                            Form ve momentum analizi metni burada yer alacak.
                        </p>
                    </div>

                    <!-- Öne Çıkan İstatistiksel Bulgular -->
                    <div class="glass-card rounded-2xl p-5 sm:p-6">
                        <h3 class="text-sm font-bold text-slate-200 uppercase tracking-wider mb-3 flex items-center gap-2">
                            <i class="fa-solid fa-list-check text-emerald-400"></i>
                            Kritik İstatistiksel Bulgular
                        </h3>
                        <ul id="res-key-insights" class="space-y-2.5 text-sm text-slate-300">
                            <!-- Maddeler JS ile doldurulacak -->
                        </ul>
                    </div>

                    <!-- Görselden Okunan Ham Veriler (Açılır/Kapanır Akordeon) -->
                    <div class="glass-card rounded-2xl overflow-hidden">
                        <button onclick="toggleExtractedData()" class="w-full px-5 py-4 flex items-center justify-between text-left hover:bg-slate-800/40 transition">
                            <span class="text-xs font-bold text-slate-300 uppercase tracking-wider flex items-center gap-2">
                                <i class="fa-solid fa-magnifying-glass-chart text-slate-400"></i>
                                Görsellerden Okunan Ham Veriler (OCR Özeti)
                            </span>
                            <i id="ocr-chevron" class="fa-solid fa-chevron-down text-slate-400 text-xs transition-transform"></i>
                        </button>
                        <div id="ocr-content" class="hidden px-5 pb-5 pt-1 border-t border-slate-800/80">
                            <p id="res-extracted-data" class="text-xs text-slate-400 leading-relaxed whitespace-pre-line font-mono bg-slate-900/70 p-3.5 rounded-xl border border-slate-800">
                                Okunan veriler...
                            </p>
                        </div>
                    </div>

                    <!-- Yasal Uyarı -->
                    <div class="p-4 rounded-xl bg-slate-900/60 border border-slate-800/80 flex items-start gap-3 text-xs text-slate-400">
                        <i class="fa-solid fa-circle-info text-slate-500 mt-0.5"></i>
                        <p>
                            <strong>Yasal Uyarı:</strong> Bu analiz ve tahmin raporu, yüklediğiniz görsellerdeki istatistiksel verilere dayanarak yapay zeka tarafından üretilmiştir. Kesinlik garantisi vermez ve yalnızca bilgilendirme/analiz amaçlıdır.
                        </p>
                    </div>

                </div>
            </div>
        </div>
    </main>

    <!-- Geçmiş Analizler Yan Çekmecesi (Drawer) -->
    <div id="history-backdrop" onclick="toggleHistoryDrawer()" class="fixed inset-0 bg-slate-950/70 backdrop-blur-sm z-40 hidden transition-opacity"></div>
    <aside id="history-drawer" class="fixed top-0 right-0 h-full w-full max-w-md bg-slate-900 border-l border-slate-800 z-50 transform translate-x-full transition-transform duration-300 flex flex-col shadow-2xl">
        <div class="p-5 border-b border-slate-800 flex items-center justify-between">
            <h2 class="text-base font-bold text-white flex items-center gap-2">
                <i class="fa-solid fa-clock-rotate-left text-emerald-400"></i>
                Geçmiş Maç Analizleri
            </h2>
            <div class="flex items-center gap-2">
                <button onclick="clearHistory()" class="text-xs text-rose-400 hover:text-rose-300 px-2.5 py-1.5 rounded-lg hover:bg-rose-500/10 transition">
                    Tümünü Sil
                </button>
                <button onclick="toggleHistoryDrawer()" class="w-8 h-8 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 flex items-center justify-center transition">
                    <i class="fa-solid fa-xmark"></i>
                </button>
            </div>
        </div>
        
        <div id="history-list" class="flex-grow overflow-y-auto p-4 space-y-3">
            <!-- Geçmiş öğeleri JS ile yüklenecek -->
        </div>
    </aside>

    <script>
        // --- UYGULAMA DURUMU (STATE) ---
        let uploadedImages = []; // { id, base64, mimeType, dataUrl }
        let currentAnalysisResult = null;
        const HISTORY_STORAGE_KEY = 'ai_match_analysis_history_v1';
        const MAX_IMAGES = 5;

        // --- BAŞLANGIÇ AYARLARI ---
        document.addEventListener('DOMContentLoaded', () => {
            setupDragAndDrop();
            setupClipboardPaste();
            updateHistoryUI();
        });

        // --- BİLDİRİM SİSTEMİ (TOAST) ---
        function showToast(message, type = 'info') {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            
            const colors = {
                success: 'bg-emerald-950/90 border-emerald-500/50 text-emerald-200',
                error: 'bg-rose-950/90 border-rose-500/50 text-rose-200',
                warning: 'bg-amber-950/90 border-amber-500/50 text-amber-200',
                info: 'bg-slate-900/95 border-slate-700 text-slate-200'
            };
            
            const icons = {
                success: 'fa-circle-check text-emerald-400',
                error: 'fa-circle-exclamation text-rose-400',
                warning: 'fa-triangle-exclamation text-amber-400',
                info: 'fa-circle-info text-blue-400'
            };

            toast.className = `pointer-events-auto flex items-center gap-3 px-4 py-3 rounded-xl border shadow-xl backdrop-blur-md text-xs sm:text-sm font-medium animate-fade-in ${colors[type] || colors.info}`;
            toast.innerHTML = `
                <i class="fa-solid ${icons[type] || icons.info} text-base"></i>
                <span class="flex-grow">${message}</span>
            `;
            
            container.appendChild(toast);
            
            setTimeout(() => {
                toast.style.opacity = '0';
                toast.style.transform = 'translateY(-10px)';
                toast.style.transition = 'all 0.3s ease';
                setTimeout(() => toast.remove(), 300);
            }, 3500);
        }

        // --- GÖRSEL YÜKLEME, SÜRÜKLE-BIRAK VE PANO (CTRL+V) ---
        function setupDragAndDrop() {
            const dropZone = document.getElementById('drop-zone');
            const fileInput = document.getElementById('file-input');

            dropZone.addEventListener('click', () => fileInput.click());

            fileInput.addEventListener('change', (e) => {
                if (e.target.files.length > 0) {
                    handleFiles(e.target.files);
                    fileInput.value = ''; // Aynı dosyayı tekrar seçebilmek için sıfırla
                }
            });

            ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
                dropZone.addEventListener(eventName, (e) => {
                    e.preventDefault();
                    e.stopPropagation();
                });
            });

            ['dragenter', 'dragover'].forEach(eventName => {
                dropZone.addEventListener(eventName, () => dropZone.classList.add('drop-zone-active'));
            });

            ['dragleave', 'drop'].forEach(eventName => {
                dropZone.addEventListener(eventName, () => dropZone.classList.remove('drop-zone-active'));
            });

            dropZone.addEventListener('drop', (e) => {
                const dt = e.dataTransfer;
                if (dt && dt.files.length > 0) {
                    handleFiles(dt.files);
                }
            });
        }

        function setupClipboardPaste() {
            window.addEventListener('paste', (e) => {
                const items = (e.clipboardData || e.originalEvent.clipboardData)?.items;
                if (!items) return;

                const imageFiles = [];
                for (let i = 0; i < items.length; i++) {
                    if (items[i].type.indexOf('image') !== -1) {
                        const file = items[i].getAsFile();
                        if (file) imageFiles.push(file);
                    }
                }

                if (imageFiles.length > 0) {
                    e.preventDefault();
                    handleFiles(imageFiles);
                    showToast('Panodaki ekran görüntüsü eklendi!', 'success');
                }
            });
        }

        function handleFiles(files) {
            const fileArray = Array.from(files);
            
            for (const file of fileArray) {
                if (!file.type.startsWith('image/')) {
                    showToast(`"${file.name}" geçerli bir görsel dosyası değil.`, 'warning');
                    continue;
                }

                if (uploadedImages.length >= MAX_IMAGES) {
                    showToast(`En fazla ${MAX_IMAGES} adet ekran görüntüsü yükleyebilirsiniz.`, 'warning');
                    break;
                }

                compressAndAddImage(file);
            }
        }

        // Görseli optimize ederek base64'e çevir (API hızı ve bellek tasarrufu için)
        function compressAndAddImage(file) {
            const reader = new FileReader();
            reader.onload = (event) => {
                const img = new Image();
                img.onload = () => {
                    const canvas = document.createElement('canvas');
                    let width = img.width;
                    let height = img.height;
                    const maxDim = 1600; // OCR okunabilirliğini koruyan ideal maksimum boyut

                    if (width > maxDim || height > maxDim) {
                        if (width > height) {
                            height = Math.round((height * maxDim) / width);
                            width = maxDim;
                        } else {
                            width = Math.round((width * maxDim) / height);
                            height = maxDim;
                        }
                    }

                    canvas.width = width;
                    canvas.height = height;
                    const ctx = canvas.getContext('2d');
                    ctx.drawImage(img, 0, 0, width, height);

                    const mimeType = 'image/jpeg';
                    const dataUrl = canvas.toDataURL(mimeType, 0.88);
                    const base64 = dataUrl.split(',')[1];

                    uploadedImages.push({
                        id: Date.now() + Math.random().toString(36).substr(2, 5),
                        base64,
                        mimeType,
                        dataUrl
                    });

                    renderImagePreviews();
                };
                img.src = event.target.result;
            };
            reader.readAsDataURL(file);
        }

        function renderImagePreviews() {
            const container = document.getElementById('image-preview-container');
            const grid = document.getElementById('image-preview-grid');
            const countText = document.getElementById('image-count-text');

            if (uploadedImages.length === 0) {
                container.classList.add('hidden');
                grid.innerHTML = '';
                return;
            }

            container.classList.remove('hidden');
            countText.textContent = `${uploadedImages.length} / ${MAX_IMAGES} görsel eklendi`;
            
            grid.innerHTML = uploadedImages.map((img, index) => `
                <div class="relative group rounded-xl overflow-hidden border border-slate-700 bg-slate-900 aspect-video">
                    <img src="${img.dataUrl}" alt="Analiz Görseli ${index + 1}" class="w-full h-full object-cover">
                    <div class="absolute inset-0 bg-slate-950/60 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                        <button onclick="removeImage('${img.id}')" class="w-8 h-8 rounded-full bg-rose-500 hover:bg-rose-600 text-white flex items-center justify-center shadow-lg transform scale-90 group-hover:scale-100 transition" title="Görseli Sil">
                            <i class="fa-solid fa-trash-can text-xs"></i>
                        </button>
                    </div>
                    <span class="absolute bottom-1.5 left-1.5 px-1.5 py-0.5 text-[10px] font-bold bg-slate-950/80 text-slate-200 rounded">
                        #${index + 1}
                    </span>
                </div>
            `).join('');
        }

        function removeImage(id) {
            uploadedImages = uploadedImages.filter(img => img.id !== id);
            renderImagePreviews();
        }

        function clearAllImages() {
            uploadedImages = [];
            renderImagePreviews();
        }

        function appendContext(text) {
            const textarea = document.getElementById('match-context');
            if (!textarea.value.includes(text.trim())) {
                textarea.value = (textarea.value ? textarea.value.trim() + ' ' : '') + text;
            }
            textarea.focus();
        }

        function resetForm() {
            clearAllImages();
            document.getElementById('match-context').value = '';
            document.getElementById('result-container').classList.add('hidden');
            document.getElementById('loading-state').classList.add('hidden');
            document.getElementById('empty-state').classList.remove('hidden');
            currentAnalysisResult = null;
            showToast('Yeni analiz için ekran temizlendi.', 'info');
        }

        // --- GEMINI API ENTEGRASYONU ---
        async function fetchWithRetry(url, options, maxRetries = 3) {
            let delay = 1000;
            for (let i = 0; i < maxRetries; i++) {
                try {
                    const response = await fetch(url, options);
                    if (!response.ok) {
                        const errText = await response.text();
                        throw new Error(`HTTP ${response.status}: ${errText}`);
                    }
                    return await response.json();
                } catch (error) {
                    if (i === maxRetries - 1) throw error;
                    await new Promise(resolve => setTimeout(resolve, delay));
                    delay *= 2;
                }
            }
        }

        async function startAnalysis() {
            if (uploadedImages.length === 0) {
                showToast('Lütfen analiz etmek için en az 1 ekran görüntüsü yükleyin veya yapıştırın.', 'warning');
                return;
            }

            const analyzeBtn = document.getElementById('analyze-btn');
            const emptyState = document.getElementById('empty-state');
            const resultContainer = document.getElementById('result-container');
            const loadingState = document.getElementById('loading-state');

            // UI Yükleme Durumuna Geçir
            analyzeBtn.disabled = true;
            emptyState.classList.add('hidden');
            resultContainer.classList.add('hidden');
            loadingState.classList.remove('hidden');

            const userContext = document.getElementById('match-context').value.trim();

            const systemPrompt = `Sen dünya çapında uzman, kıdemli bir spor veri analisti ve istatistik modelleme uzmanısın. 
Görevin, kullanıcının sana gönderdiği maç istatistikleri, form grafikleri, H2H (kafa kafaya) verileri, xG (gol beklentisi) veya bahis oranları ekran görüntülerini (OCR ile derinlemesine okuyarak) analiz etmek ve Türkçe dilinde profesyonel, mantıklı, veriye dayalı bir maç tahmin raporu sunmaktır.

KURALLAR:
1. Görsellerdeki tüm takım isimlerini, lig bilgisini, istatistikleri, oranları ve form serilerini dikkatlice oku.
2. Eğer görsellerde takım isimleri net görünmüyorsa, mevcut istatistiklere göre "Ev Sahibi" ve "Deplasman" olarak adlandır.
3. Olasılık yüzdelerinin (homeWinProb + drawProb + awayWinProb) toplamı kesinlikle 100 olmalıdır.
4. Tahminlerin görsellerdeki verilerle tutarlı ve gerçekçi olsun. Asla abartılı veya temelsiz iddialarda bulunma.
5. Yanıtını SADECE belirtilen JSON şemasına uygun olarak döndür.`;

            const userPrompt = `Lütfen ekteki ${uploadedImages.length} adet maç analiz ekran görüntüsünü detaylıca incele ve yapılandırılmış maç tahmin raporunu oluştur.${userContext ? `\n\nKullanıcının Eklediği Maç Bağlamı / Notlar: "${userContext}"` : ''}`;

            // Görsel ve metin parçalarını hazırla
            const parts = [{ text: userPrompt }];
            uploadedImages.forEach(img => {
                parts.push({
                    inlineData: {
                        mimeType: img.mimeType,
                        data: img.base64
                    }
                });
            });

            const payload = {
                contents: [{
                    role: "user",
                    parts: parts
                }],
                systemInstruction: {
                    parts: [{ text: systemPrompt }]
                },
                generationConfig: {
                    responseMimeType: "application/json",
                    responseSchema: {
                        type: "OBJECT",
                        properties: {
                            matchTitle: { type: "STRING", description: "Maçın adı (Örn: Galatasaray vs Fenerbahçe)" },
                            league: { type: "STRING", description: "Lig veya turnuva adı (Bilinmiyorsa 'Genel Analiz')" },
                            extractedDataSummary: { type: "STRING", description: "Görsellerden okunan temel istatistiklerin, oranların ve verilerin madde madde özeti" },
                            formAndMomentum: { type: "STRING", description: "İki takımın son form durumu, xG performansı ve momentum karşılaştırması (2-3 cümle)" },
                            keyInsights: {
                                type: "ARRAY",
                                items: { type: "STRING" },
                                description: "Analizi destekleyen 3 ila 5 adet kritik istatistiksel bulgu"
                            },
                            homeTeamName: { type: "STRING", description: "Ev sahibi takımın kısa adı" },
                            awayTeamName: { type: "STRING", description: "Deplasman takımının kısa adı" },
                            homeWinProb: { type: "INTEGER", description: "Ev sahibi galibiyet olasılığı (%)" },
                            drawProb: { type: "INTEGER", description: "Beraberlik olasılığı (%)" },
                            awayWinProb: { type: "INTEGER", description: "Deplasman galibiyet olasılığı (%)" },
                            primaryPrediction: { type: "STRING", description: "En mantıklı ana tahmin (Örn: MS 1, MS 2 & 1.5 Üst, 2.5 Üst, ÇŞ 1X vb.)" },
                            overUnderPrediction: { type: "STRING", description: "Alt/Üst tahmini ve yüzdesi (Örn: 2.5 ÜST (%68))" },
                            overUnderNote: { type: "STRING", description: "Alt/Üst tahmininin kısa istatistiksel gerekçesi" },
                            bttsPrediction: { type: "STRING", description: "Karşılıklı Gol tahmini ve yüzdesi (Örn: KG VAR (%62))" },
                            bttsNote: { type: "STRING", description: "KG tahmininin kısa istatistiksel gerekçesi" },
                            correctScore: { type: "STRING", description: "En olası kesin skor tahmini (Örn: 2 - 1)" },
                            confidenceScore: { type: "INTEGER", description: "Tahmine duyulan istatistiksel güven yüzdesi (50 ile 95 arası)" },
                            riskLevel: { type: "STRING", enum: ["Düşük Risk", "Orta Risk", "Yüksek Risk"], description: "Tahminin risk seviyesi" }
                        },
                        required: [
                            "matchTitle", "league", "extractedDataSummary", "formAndMomentum",
                            "keyInsights", "homeTeamName", "awayTeamName", "homeWinProb",
                            "drawProb", "awayWinProb", "primaryPrediction", "overUnderPrediction",
                            "overUnderNote", "bttsPrediction", "bttsNote", "correctScore",
                            "confidenceScore", "riskLevel"
                        ]
                    }
                }
            };

            const apiKey = ""; // Çalışma zamanında otomatik sağlanır
            const apiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key=${apiKey}`;

            try {
                const result = await fetchWithRetry(apiUrl, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });

                const rawText = result?.candidates?.[0]?.content?.parts?.[0]?.text;
                if (!rawText) {
                    throw new Error("Yapay zekadan geçerli bir yanıt alınamadı.");
                }

                const parsedData = JSON.parse(rawText);
                
                // Olasılık toplamını 100'e normalize et (güvenlik önlemi)
                const totalProb = (parsedData.homeWinProb || 0) + (parsedData.drawProb || 0) + (parsedData.awayWinProb || 0);
                if (totalProb > 0 && totalProb !== 100) {
                    parsedData.homeWinProb = Math.round((parsedData.homeWinProb / totalProb) * 100);
                    parsedData.drawProb = Math.round((parsedData.drawProb / totalProb) * 100);
                    parsedData.awayWinProb = 100 - parsedData.homeWinProb - parsedData.drawProb;
                }

                currentAnalysisResult = parsedData;
                renderAnalysisReport(parsedData);
                saveToHistory(parsedData);
                showToast('Maç analizi başarıyla tamamlandı!', 'success');

            } catch (error) {
                console.error("Analiz Hatası:", error);
                loadingState.classList.add('hidden');
                emptyState.classList.remove('hidden');
                showToast('Analiz sırasında bir hata oluştu. Lütfen görselleri kontrol edip tekrar deneyin.', 'error');
            } finally {
                analyzeBtn.disabled = false;
            }
        }

        // --- SONUÇ RAPORUNU EKRANA BASMA ---
        function renderAnalysisReport(data) {
            document.getElementById('loading-state').classList.add('hidden');
            document.getElementById('empty-state').classList.add('hidden');
            const resultContainer = document.getElementById('result-container');
            resultContainer.classList.remove('hidden');

            // Başlık ve Temel Bilgiler
            document.getElementById('res-league').textContent = data.league || 'Maç Analizi';
            document.getElementById('res-match-title').textContent = data.matchTitle;
            document.getElementById('res-primary-pick').textContent = data.primaryPrediction;
            document.getElementById('res-correct-score').textContent = data.correctScore;
            document.getElementById('res-confidence').textContent = `%${data.confidenceScore}`;

            // Risk Rozeti Renklendirmesi
            const riskBadge = document.getElementById('res-risk-badge');
            riskBadge.innerHTML = `<i class="fa-solid fa-shield-halved"></i><span>${data.riskLevel}</span>`;
            riskBadge.className = 'px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 border ';
            
            if (data.riskLevel === 'Düşük Risk') {
                riskBadge.className += 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30';
            } else if (data.riskLevel === 'Yüksek Risk') {
                riskBadge.className += 'bg-rose-500/15 text-rose-400 border-rose-500/30';
            } else {
                riskBadge.className += 'bg-amber-500/15 text-amber-400 border-amber-500/30';
            }

            // Olasılık Barları
            document.getElementById('label-home').textContent = `${data.homeTeamName || 'Ev Sahibi'} (1)`;
            document.getElementById('label-away').textContent = `${data.awayTeamName || 'Deplasman'} (2)`;
            
            document.getElementById('prob-home').textContent = `%${data.homeWinProb}`;
            document.getElementById('prob-draw').textContent = `%${data.drawProb}`;
            document.getElementById('prob-away').textContent = `%${data.awayWinProb}`;

            document.getElementById('bar-home').style.width = `${data.homeWinProb}%`;
            document.getElementById('bar-draw').style.width = `${data.drawProb}%`;
            document.getElementById('bar-away').style.width = `${data.awayWinProb}%`;

            // Alt/Üst ve KG Var/Yok
            document.getElementById('res-over-under').textContent = data.overUnderPrediction;
            document.getElementById('res-over-under-note').textContent = data.overUnderNote;
            document.getElementById('res-btts').textContent = data.bttsPrediction;
            document.getElementById('res-btts-note').textContent = data.bttsNote;

            // Form & Momentum
            document.getElementById('res-form-comparison').textContent = data.formAndMomentum;

            // İstatistiksel Bulgular Listesi
            const insightsList = document.getElementById('res-key-insights');
            insightsList.innerHTML = (data.keyInsights || []).map(item => `
                <li class="flex items-start gap-2.5 bg-slate-900/50 p-3 rounded-xl border border-slate-800/70">
                    <i class="fa-solid fa-check-circle text-emerald-400 mt-1 text-xs"></i>
                    <span>${item}</span>
                </li>
            `).join('');

            // Okunan Ham Veriler
            document.getElementById('res-extracted-data').textContent = data.extractedDataSummary;

            // Mobilde sonuç alanına yumuşak kaydırma
            if (window.innerWidth < 1024) {
                resultContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        }

        function toggleExtractedData() {
            const content = document.getElementById('ocr-content');
            const chevron = document.getElementById('ocr-chevron');
            content.classList.toggle('hidden');
            chevron.classList.toggle('rotate-180');
        }

        // --- RAPORU PANOYA KOPYALAMA ---
        function copyReportToClipboard() {
            if (!currentAnalysisResult) return;
            const r = currentAnalysisResult;
            const textReport = `⚽ AI MAÇ ANALİZ RAPORU
🏆 ${r.league} | ${r.matchTitle}
🎯 Ana Tahmin: ${r.primaryPrediction} (Güven: %${r.confidenceScore} | ${r.riskLevel})
🔢 Skor Tahmini: ${r.correctScore}
📊 Olasılıklar: MS1 %${r.homeWinProb} | X %${r.drawProb} | MS2 %${r.awayWinProb}
🥅 Gol Tahminleri: ${r.overUnderPrediction} | ${r.bttsPrediction}
📈 Form Özeti: ${r.formAndMomentum}`;

            const tempTextarea = document.createElement('textarea');
            tempTextarea.value = textReport;
            document.body.appendChild(tempTextarea);
            tempTextarea.select();
            try {
                document.execCommand('copy');
                showToast('Analiz özeti panoya kopyalandı!', 'success');
            } catch (err) {
                showToast('Kopyalama başarısız oldu.', 'error');
            }
            document.body.removeChild(tempTextarea);
        }

        // --- GEÇMİŞ ANALİZLER (LOCALSTORAGE) ---
        function getHistory() {
            try {
                return JSON.parse(localStorage.getItem(HISTORY_STORAGE_KEY)) || [];
            } catch {
                return [];
            }
        }

        function saveToHistory(analysisData) {
            const history = getHistory();
            const newEntry = {
                id: Date.now(),
                timestamp: new Date().toLocaleString('tr-TR', { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' }),
                data: analysisData
            };
            
            // En son 20 analizi sakla
            const updatedHistory = [newEntry, ...history].slice(0, 20);
            localStorage.setItem(HISTORY_STORAGE_KEY, JSON.stringify(updatedHistory));
            updateHistoryUI();
        }

        function updateHistoryUI() {
            const history = getHistory();
            const badge = document.getElementById('history-badge');
            const list = document.getElementById('history-list');

            if (history.length > 0) {
                badge.textContent = history.length;
                badge.classList.remove('hidden');
            } else {
                badge.classList.add('hidden');
            }

            if (history.length === 0) {
                list.innerHTML = `
                    <div class="text-center py-12 text-slate-500">
                        <i class="fa-regular fa-folder-open text-3xl mb-3 block"></i>
                        <p class="text-sm">Henüz kaydedilmiş bir maç analiziniz bulunmuyor.</p>
                    </div>
                `;
                return;
            }

            list.innerHTML = history.map(item => {
                const d = item.data;
                const riskColor = d.riskLevel === 'Düşük Risk' ? 'text-emerald-400' : (d.riskLevel === 'Yüksek Risk' ? 'text-rose-400' : 'text-amber-400');
                return `
                    <div class="p-4 rounded-xl bg-slate-850 border border-slate-800 hover:border-emerald-500/50 transition group relative">
                        <div onclick="loadHistoryItem(${item.id})" class="cursor-pointer pr-7">
                            <div class="flex items-center justify-between text-[11px] text-slate-400 mb-1">
                                <span>${item.timestamp}</span>
                                <span class="${riskColor} font-semibold">${d.riskLevel}</span>
                            </div>
                            <h4 class="text-sm font-bold text-white group-hover:text-emerald-400 transition truncate mb-1.5">
                                ${d.matchTitle}
                            </h4>
                            <div class="flex items-center justify-between text-xs">
                                <span class="px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-300 font-semibold border border-emerald-500/20">
                                    ${d.primaryPrediction}
                                </span>
                                <span class="text-slate-300 font-mono">Skor: <strong>${d.correctScore}</strong></span>
                            </div>
                        </div>
                        <button onclick="deleteHistoryItem(${item.id})" title="Sil" class="absolute top-3.5 right-3 text-slate-500 hover:text-rose-400 p-1 transition">
                            <i class="fa-solid fa-trash-can text-xs"></i>
                        </button>
                    </div>
                `;
            }).join('');
        }

        function loadHistoryItem(id) {
            const history = getHistory();
            const found = history.find(item => item.id === id);
            if (found) {
                currentAnalysisResult = found.data;
                renderAnalysisReport(found.data);
                toggleHistoryDrawer();
                showToast('Geçmiş analiz raporu yüklendi.', 'info');
            }
        }

        function deleteHistoryItem(id) {
            const history = getHistory().filter(item => item.id !== id);
            localStorage.setItem(HISTORY_STORAGE_KEY, JSON.stringify(history));
            updateHistoryUI();
        }

        function clearHistory() {
            localStorage.removeItem(HISTORY_STORAGE_KEY);
            updateHistoryUI();
            showToast('Tüm analiz geçmişi temizlendi.', 'info');
        }

        function toggleHistoryDrawer() {
            const drawer = document.getElementById('history-drawer');
            const backdrop = document.getElementById('history-backdrop');
            
            const isClosed = drawer.classList.contains('translate-x-full');
            if (isClosed) {
                backdrop.classList.remove('hidden');
                drawer.classList.remove('translate-x-full');
            } else {
                drawer.classList.add('translate-x-full');
                backdrop.classList.add('hidden');
            }
        }
    </script>
</body>
</html>r
